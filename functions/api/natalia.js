// POST /api/natalia. Keep the existing /api/submit contract independent.
const origins = ['https://cargorapido.com', 'https://www.cargorapido.com'];
const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/;
const forbidden = /[\u0000-\u001f\u007f-\u009f\u2028-\u202e\u2066-\u2069]/u;
const fields = ['id', 'from', 'to', 'message', 'contactType', 'contact', 'consent'];
const maxBytes = 8192;
const encode = new TextEncoder();

function reply(status, error, number, id) {
  return Response.json(error ? { ok: false, error, number } : { ok: true, id, number }, {
    status,
    headers: { 'Cache-Control': 'no-store', ...(status === 429 ? { 'Retry-After': '60' } : {}) }
  });
}

async function readBody(request) {
  if (Number(request.headers.get('Content-Length')) > maxBytes) return null;
  const reader = request.body.getReader();
  const bytes = new Uint8Array(maxBytes);
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    if (size + value.length > maxBytes) {
      await reader.cancel();
      return null;
    }
    bytes.set(value, size);
    size += value.length;
  }
  return { data: JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes.subarray(0, size))) };
}

function normalize(data) {
  if (!data || data.consent !== true || Object.keys(data).some(key => !fields.includes(key))) return;
  if (!fields.slice(0, -1).every(key => typeof data[key] === 'string') || !uuid.test(data.id)) return;
  const from = data.from.trim(), to = data.to.trim();
  const message = data.message.trim().replace(/\r?\n/g, ' ');
  const contact = data.contact.trim();
  if ([from, to, message, contact].some(s => forbidden.test(s) || s.length < 2)) return;
  if (from.length > 160 || to.length > 160 || message.length > 1000 || contact.length > 33) return;
  if (data.contactType === 'phone') {
    if (!contact.startsWith('+') || !/^\+[1-9]\d{8,14}$/.test(contact.replace(/[ ()-]/g, ''))) return;
  } else if (data.contactType !== 'telegram' || !/^@[a-zA-Z][a-zA-Z0-9_]{4,31}$/.test(contact)) {
    return;
  }
  return { id: data.id, from, to, message, contactType: data.contactType, contact };
}

async function digest(secret, value) {
  const key = await crypto.subtle.importKey('raw', encode.encode(secret),
    { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const bytes = await crypto.subtle.sign('HMAC', key, encode.encode('cargo-widget-v1:' + value));
  return btoa(String.fromCharCode(...new Uint8Array(bytes)));
}

// Each conditional write runs atomically on the D1 primary, across isolates.
async function allow(db, bucket, now, count) {
  const result = await db.prepare(
    'INSERT INTO widget_hits(bucket, at) SELECT ?1, ?2 WHERE ' +
    '(SELECT COUNT(*) FROM widget_hits WHERE bucket = ?1 AND at > ?3) < ?4'
  ).bind(bucket, now, now - 60000, count).run();
  return result.meta.changes === 1;
}

async function notify(env, data) {
  const text = [
    'Источник: Виджет сайта',
    'Заявка № ' + data.number,
    'Откуда: ' + data.from,
    'Куда: ' + data.to,
    'Сообщение: ' + data.message,
    (data.contactType === 'phone' ? 'Телефон: ' : 'Telegram: ') + data.contact
  ].join('\n');
  try {
    // Plain text only. No parse_mode, redirects, user-provided URLs or automatic retries.
    const res = await fetch('https://api.telegram.org/bot' + env.BOT_TOKEN + '/sendMessage', {
      // Workers supports manual/follow only. Never forward the payload to a redirect.
      method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(10000),
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ chat_id: env.CHAT_ID, text, disable_web_page_preview: true })
    });
    if (res.status >= 300 && res.status < 400) return { state: 'unknown' };
    const body = await res.json();
    if (res.ok && body.ok === true && Number.isSafeInteger(body.result?.message_id)) {
      return { state: 'sent', messageId: body.result.message_id };
    }
    if (body.ok === false && body.error_code >= 400 && body.error_code < 500) {
      return { state: 'rejected' };
    }
  } catch {
    // A lost response is not evidence of non-delivery. Never log the bot URL or PII.
  }
  return { state: 'unknown' };
}

function previous(row, data, fingerprint) {
  if (!row || row.fingerprint !== fingerprint) return reply(409, 'id_conflict');
  if (row.state === 'sent') return reply(200, null, row.number, data.id);
  if (row.state === 'rejected') return reply(424, 'telegram_rejected', row.number);
  return reply(409, row.state === 'sending' ? 'in_progress' : 'unconfirmed', row.number);
}

async function deliver(db, env, data) {
  const result = await notify(env, data);
  const saved = await db.prepare(
    "UPDATE widget_requests SET state = ?, telegram_message_id = ?, updated_at = ? WHERE id = ? AND state = 'sending'"
  ).bind(result.state, result.messageId ?? null, Date.now(), data.id).run();
  if (saved.meta.changes !== 1) return reply(503, 'unconfirmed', data.number);
  if (result.state === 'sent') return reply(200, null, data.number, data.id);
  // Keep the ticket and retry instructions in JSON instead of an edge-generated 502 page.
  return reply(424, result.state === 'rejected' ? 'telegram_rejected' : 'unconfirmed', data.number);
}

// Readiness probe for releases. No application is submitted and no data is read.
export async function onRequestGet({ env }) {
  let ready = false;
  if (env.WIDGET_DB && env.BOT_TOKEN && env.CHAT_ID) {
    try {
      await env.WIDGET_DB.prepare(
        'SELECT seq, id, fingerprint, state, updated_at, telegram_message_id, bucket, at ' +
        'FROM widget_requests, widget_hits WHERE 0'
      ).all();
      ready = true;
    } catch { /* Do not return configuration or database errors. */ }
  }
  return new Response(null, {
    status: ready ? 204 : 503,
    headers: { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' }
  });
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const origin = request.headers.get('Origin');
  if (!origins.includes(origin) || new URL(request.url).origin !== origin) return reply(403, 'forbidden');
  if (request.headers.get('Content-Type')?.split(';')[0].trim().toLowerCase() !== 'application/json') {
    return reply(415, 'json_required');
  }
  const db = env.WIDGET_DB;
  if (!db || !env.BOT_TOKEN || !env.CHAT_ID) return reply(503, 'unavailable');
  try {
    const now = Date.now();
    const ipKey = await digest(env.BOT_TOKEN, 'ip:' + (request.headers.get('CF-Connecting-IP') || 'unknown'));
    if (!await allow(db, 'post:' + ipKey, now, 30)) return reply(429, 'rate_limit');
    await db.prepare('DELETE FROM widget_hits WHERE at <= ?').bind(now - 60000).run();
    let body;
    try { body = await readBody(request); }
    catch { return reply(400, 'invalid_json'); }
    if (!body) return reply(413, 'too_large');
    const data = normalize(body.data);
    if (!data) return reply(422, 'validation');

    const fingerprint = await digest(env.BOT_TOKEN, JSON.stringify(data));
    // Keep the UUID for idempotency. The public number comes from a non-reused
    // database sequence, starting at CR-10001 and growing past CR-99999.
    const lookup = db.prepare(
      "SELECT fingerprint, state, 'CR-' || (10000 + seq) AS number FROM widget_requests WHERE id = ?"
    ).bind(data.id);
    const row = await lookup.first();
    if (row && (row.fingerprint !== fingerprint || row.state !== 'rejected')) {
      return previous(row, data, fingerprint);
    }
    if (!await allow(db, 'send:' + ipKey, now, 3)) return reply(429, 'rate_limit');

    // A retry can claim only a confirmed rejection with an identical payload.
    const claim = db.prepare(
      "INSERT INTO widget_requests(id, fingerprint, state, updated_at) VALUES (?1, ?2, 'sending', ?3) " +
      "ON CONFLICT(id) DO UPDATE SET state = 'sending', updated_at = excluded.updated_at " +
      "WHERE state = 'rejected' AND fingerprint = excluded.fingerprint"
    ).bind(data.id, fingerprint, now);
    const [write, read] = await db.batch([claim, lookup]);
    const current = read.results[0];
    if (write.meta.changes !== 1) return previous(current, data, fingerprint);
    data.number = current.number;

    // Finish recording an explicit submission even if the browser disconnects.
    const delivery = deliver(db, env, data).catch(() => reply(503, 'unconfirmed', data.number));
    context.waitUntil?.(delivery.then(() => {}));
    return await delivery;
  } catch {
    return reply(503, 'unavailable');
  }
}
