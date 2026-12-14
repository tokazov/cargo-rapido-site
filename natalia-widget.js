// Field events stay in this script-free frame, outside site analytics and the main form.
// Only static markup enters srcdoc. All dynamic messages are assigned with textContent.
const fields = `<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; form-action 'none'; base-uri 'none'">
  <title>Заявка на перевозку</title>
  <link rel="stylesheet" href="/natalia-widget.css">
</head>
<body class="ym-hide-content">
  <form method="dialog" autocomplete="off" novalidate>
    <fieldset id="details">
      <legend class="sr-only">Маршрут, груз и контакт для ответа</legend>
      <div class="stack">
        <div class="route">
          <label class="entry" for="pickup">
            <svg class="marker start" viewBox="0 0 24 24" aria-hidden="true">
              <circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3.2" fill="currentColor" stroke="none"/>
            </svg>
            <span>Откуда</span>
            <input id="pickup" class="ym-disable-keys" placeholder="Город или адрес забора" enterkeyhint="next" required minlength="2" maxlength="160">
          </label>
          <label class="entry" for="destination">
            <svg class="marker finish" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z" fill="currentColor" stroke="none"/>
              <circle cx="12" cy="10" r="3" stroke="none" fill="white"/>
            </svg>
            <span>Куда</span>
            <input id="destination" class="ym-disable-keys" placeholder="Город или адрес доставки" enterkeyhint="next" required minlength="2" maxlength="160">
          </label>
          <button id="swap-route" type="button" title="Поменять адреса местами" aria-label="Поменять адреса местами">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 19V4M4 8l4-4 4 4m4-3v15m-4-4 4 4 4-4"/></svg>
          </button>
          <span class="sr-only" id="route-notice" role="status"></span>
        </div>
        <label class="entry package" for="cargo">
          <svg class="marker box" viewBox="0 0 24 24" aria-hidden="true">
            <path d="m12 2 9 5v10l-9 5-9-5V7zM3 7l9 5 9-5m-9 5v10M7.5 4.5l9 5v3.1"/>
          </svg>
          <span>Описание груза</span>
          <textarea id="cargo" class="ym-disable-keys" rows="2" placeholder="Что везём, вес и габариты" minlength="2" maxlength="1000" required></textarea>
        </label>
        <fieldset id="method">
          <legend>Как с вами связаться?</legend>
          <div class="options">
            <label><input type="radio" name="method" value="phone" checked>
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3H4.5A1.5 1.5 0 0 0 3 4.7 18.5 18.5 0 0 0 19.3 21a1.5 1.5 0 0 0 1.7-1.5V17a1.5 1.5 0 0 0-1.2-1.5l-3.1-.7a1.5 1.5 0 0 0-1.5.5L14 16.7A17 17 0 0 1 7.3 10l1.4-1.2a1.5 1.5 0 0 0 .5-1.5l-.7-3.1A1.5 1.5 0 0 0 7 3Z"/></svg>
              Телефон
            </label>
            <label><input type="radio" name="method" value="telegram">
              <svg viewBox="0 0 24 24" aria-hidden="true" class="telegram">
                <circle cx="12" cy="12" r="12" fill="#159add" stroke="none"/>
                <path fill="white" stroke="none" d="M5.55 11.64 17.7 6.93c.85-.3 1.14.2 1.04.94l-2.07 9.36c-.15.74-.62.82-1.22.45l-4.2-3.1c-.53-.41-.2-.75.07-1.01l4.42-4.12c.2-.21.06-.29-.19-.13l-5.69 3.6c-.43.26-.75.32-1.27.17l-2.98-.92c-.53-.17-.53-.34-.06-.53Z"/>
              </svg>
              Telegram
            </label>
          </div>
        </fieldset>
        <input id="contact" type="tel" inputmode="tel" class="ym-disable-keys" autocapitalize="off" spellcheck="false"
          enterkeyhint="done" placeholder="+ Код страны и номер" aria-label="Телефон с кодом страны" maxlength="33" required>
        <div class="consent">
          <input type="checkbox" id="consent" required>
          <label for="consent">Я согласен(а) с <a href="/politika-konfidencialnosti/" target="_blank" rel="noopener noreferrer">Политикой конфиденциальности</a></label>
        </div>
      </div>
    </fieldset>
    <div id="actions">
      <p role="alert" id="error"></p>
      <button type="submit">
        <span>Отправить и закрыть</span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>
      </button>
    </div>
  </form>
  <div role="status" id="sent" tabindex="-1" hidden>
    <svg class="success-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4.5 4.5L19 7"/></svg>
    <strong>Заявка отправлена</strong>
    <button id="copy-ticket" type="button" aria-label="Скопировать номер заявки" title="Скопировать номер заявки">
      <span id="ticket"></span>
      <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="13" rx="3"/><path d="M15 5a2 2 0 0 0-2-2H6a3 3 0 0 0-3 3v7a2 2 0 0 0 2 2"/></svg>
    </button>
    <span id="copy-result" role="status"></span>
  </div>
</body></html>`;

export function createWidget(launcher) {
  const panel = document.createElement('dialog');
  panel.id = 'nat-panel';
  panel.className = 'ym-hide-content';
  panel.setAttribute('aria-labelledby', 'nat-title');
  panel.setAttribute('aria-describedby', 'nat-hint nat-avatar-label');
  panel.innerHTML = `
    <div class="nat-head">
      <div class="nat-profile">
        <span id="nat-avatar-label">ИИ-аватар</span>
      </div>
      <div class="nat-name">
        <div id="nat-title">Написать Наталье</div>
        <p id="nat-hint">Ответит по телефону</p>
      </div>
      <svg class="nat-flight" viewBox="0 0 156 84" fill="none" aria-hidden="true">
        <path d="M2 85C25 63 74 83 83 57C90 36 57 42 65 56C72 69 103 61 120 33" stroke="#dae4ff" stroke-opacity=".75" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="3 5"/>
        <path transform="translate(125 26) rotate(33)" fill="#ff9b4b" d="M-1.9-10Q0-16 1.9-10L2.6-3 13 3.5v2.9L2.1 3.8l-.8 6 3.4 2.4v1.9L0 13l-4.7 1.1v-1.9l3.4-2.4-.8-6L-13 6.4V3.5L-2.6-3Z"/>
      </svg>
      <button id="nat-close" type="button" aria-label="Закрыть" autofocus>
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
          <path d="M4.5 4.5l11 11M15.5 4.5l-11 11"/>
        </svg>
      </button>
    </div>
    <iframe title="Заявка на перевозку" class="ym-hide-content"></iframe>`;
  panel.querySelector('.nat-profile').prepend(launcher.firstElementChild.cloneNode(true));
  launcher.setAttribute('aria-controls', panel.id);
  const close = panel.querySelector('button');
  const frame = panel.querySelector('iframe');
  const view = window.visualViewport;
  const heading = panel.querySelector('.nat-head');
  const hint = panel.querySelector('#nat-hint');
  let stack, actions;
  function keepFieldVisible() {
    const active = frame.contentDocument?.activeElement;
    if (!active?.matches('input,textarea')) return;
    // At the last field, keep the consent row within reach above the keyboard.
    if (active.id === 'contact') {
      const scroll = active.closest('#details');
      scroll.scrollTop = scroll.scrollHeight;
    }
    active.scrollIntoView({ block: 'nearest' });
  }
  function fit() {
    if (!panel.open) return;
    const height = view?.height || innerHeight;
    panel.style.setProperty('--room', height + 'px');
    panel.style.setProperty('--offset', (view?.offsetTop || 0) + 'px');
    panel.classList.toggle('nat-short', height < 575);
    // Size the form from the outer viewport, independent of its previous iframe height.
    frame.contentDocument?.documentElement?.classList.toggle('compact', height < 635);
    if (stack?.offsetHeight) {
      const ideal = heading.offsetHeight + stack.offsetHeight + actions.offsetHeight;
      panel.style.setProperty('--ideal', ideal + 'px');
    }
    keepFieldVisible();
  }

  close.addEventListener('click', () => panel.close());
  panel.addEventListener('close', () => {
    view?.removeEventListener('resize', fit);
    view?.removeEventListener('scroll', fit);
    window.removeEventListener('resize', fit);
    launcher.setAttribute('aria-expanded', 'false');
    launcher.focus({ preventScroll: true });
  });

  frame.addEventListener('load', () => {
    const doc = frame.contentDocument;
    const form = doc.querySelector('form');
    if (!form) return;
    stack = doc.querySelector('.stack');
    actions = doc.getElementById('actions');
    const observer = new ResizeObserver(fit);
    [stack, actions, heading].forEach(element => observer.observe(element));
    fit();
    const byId = id => doc.getElementById(id);
    const pickup = byId('pickup'), destination = byId('destination');
    const details = byId('details'), contact = byId('contact'), consent = byId('consent');
    contact.addEventListener('focus', keepFieldVisible);
    const error = byId('error'), sent = byId('sent');
    const submit = form.querySelector('button[type="submit"]'), caption = submit.querySelector('span');
    const drafts = { phone: '', telegram: '' };
    let method = 'phone', busy = false, attempt, resetTimer, uncertain = false;

    doc.addEventListener('keydown', event => {
      if (event.key === 'Escape') {
        event.preventDefault();
        panel.close();
      }
      if (event.key !== 'Enter' || event.isComposing) return;
      if (event.target === pickup || event.target === destination || event.target === contact) {
        event.preventDefault();
        const next = event.target === pickup ? destination : event.target === destination ? byId('cargo') : consent;
        next.focus();
      }
    });
    function clearError() {
      error.textContent = '';
      for (const el of form.querySelectorAll('[aria-invalid]')) {
        el.removeAttribute('aria-invalid');
        el.removeAttribute('aria-describedby');
      }
    }
    function invalid(el, text) {
      el.setAttribute('aria-invalid', 'true');
      el.setAttribute('aria-describedby', 'error');
      error.textContent = text;
      el.focus();
      el.scrollIntoView({ block: 'nearest' });
    }
    byId('swap-route').addEventListener('click', () => {
      [pickup.value, destination.value] = [destination.value, pickup.value];
      clearError();
      byId('route-notice').textContent = 'Адреса поменялись местами';
    });
    function switchContact(next) {
      drafts[method] = contact.value;
      method = next;
      const phone = next === 'phone';
      contact.type = phone ? 'tel' : 'text';
      contact.inputMode = phone ? 'tel' : 'text';
      contact.placeholder = phone ? '+ Код страны и номер' : '@username';
      contact.setAttribute('aria-label', phone ? 'Телефон с кодом страны' : 'Telegram @username');
      contact.value = drafts[method];
    }
    byId('method').addEventListener('change', event => {
      switchContact(event.target.value);
      hint.textContent = method === 'phone' ? 'Ответит по телефону' : 'Ответит в Telegram';
    });
    form.addEventListener('input', clearError);
    function reset() {
      clearTimeout(resetTimer);
      byId('copy-result').textContent = '';
      hint.textContent = 'Ответит по телефону';
      form.hidden = false;
      sent.hidden = true;
      panel.classList.remove('nat-sent');
      details.scrollTop = 0;
    }
    byId('copy-ticket').addEventListener('click', async () => {
      const ticket = byId('ticket');
      clearTimeout(resetTimer);
      try {
        await navigator.clipboard.writeText(ticket.textContent);
        byId('copy-result').textContent = 'Номер скопирован';
      } catch {
        doc.getSelection().selectAllChildren(ticket);
        byId('copy-result').textContent = 'Номер выделен для копирования';
      }
      if (!sent.hidden) resetTimer = setTimeout(() => panel.close(), 3400);
    });
    panel.addEventListener('close', () => { if (!sent.hidden) reset(); });

    form.addEventListener('submit', async event => {
      event.preventDefault();
      if (busy || form.hidden) return;
      clearError();
      const data = {
        from: byId('pickup').value.trim(), to: byId('destination').value.trim(),
        message: byId('cargo').value.trim().replace(/\r?\n/g, ' '),
        contactType: method, contact: contact.value.trim(), consent: consent.checked
      };
      const bad = /[\u0000-\u001f\u007f-\u009f\u2028-\u202e\u2066-\u2069]/u;
      for (const [key, id, text, max] of [
        ['from', 'pickup', 'Укажите город или адрес забора.', 160],
        ['to', 'destination', 'Укажите город или адрес доставки.', 160],
        ['message', 'cargo', 'Опишите груз для перевозки.', 1000]
      ]) {
        if (data[key].length < 2 || data[key].length > max || bad.test(data[key])) return invalid(byId(id), text);
      }
      if (method === 'phone' && (!data.contact.startsWith('+') || !/^\+[1-9]\d{8,14}$/.test(data.contact.replace(/[ ()-]/g, '')))) {
        return invalid(contact, 'Введите +, код страны и номер (9–15 цифр).');
      }
      if (method === 'telegram' && !/^@[a-zA-Z][a-zA-Z0-9_]{4,31}$/.test(data.contact)) {
        return invalid(contact, 'Введите @username от 5 до 32 знаков после @, начиная с латинской буквы.');
      }
      if (!data.consent) return invalid(consent, 'Подтвердите согласие с политикой конфиденциальности.');

      // Retain the same ID through retries, including a lost HTTP response.
      const snapshot = JSON.stringify(data);
      if (attempt?.snapshot !== snapshot) attempt = { id: crypto.randomUUID(), snapshot };
      busy = true;
      details.disabled = submit.disabled = true;
      caption.textContent = 'Отправляем…';
      try {
        const response = await fetch('/api/natalia', {
          method: 'POST', credentials: 'omit', redirect: 'error', referrerPolicy: 'origin',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ id: attempt.id, ...data }),
          signal: AbortSignal.timeout(16000)
        });
        const result = await response.json();
        if (typeof result.number === 'string' && /^CR-\d{5,}$/.test(result.number)) {
          attempt.number = result.number;
        }
        if (response.ok && result.ok === true && result.id === attempt.id) {
          uncertain = false;
          byId('ticket').textContent = attempt.number || '';
          byId('copy-ticket').hidden = !attempt.number;
          form.reset();
          switchContact('phone');
          drafts.phone = drafts.telegram = contact.value = '';
          attempt = null;
          if (panel.open) {
            form.hidden = true;
            sent.hidden = false;
            panel.classList.add('nat-sent');
            sent.focus();
            resetTimer = setTimeout(() => panel.close(), 3600);
          } else reset();
        } else if (['unconfirmed', 'in_progress', 'id_conflict'].includes(result.error)) {
          uncertain = true;
          error.textContent = attempt.number
            ? 'Нет подтверждения.\nУточните статус ' + attempt.number + ' у менеджера.'
            : 'Нет подтверждения. Проверьте отправку заявки.';
        } else if (response.status === 429) {
          error.textContent = 'Слишком много попыток. Повторите через минуту.';
        } else {
          if (result.error === 'telegram_rejected') uncertain = false;
          error.textContent = 'Не удалось отправить. Попробуйте ещё раз.';
        }
      } catch {
        uncertain = true;
        error.textContent = 'Нет ответа сервера. Проверьте отправку заявки' +
          (attempt.number ? '\n' + attempt.number : '') + '.';
      } finally {
        busy = false;
        details.disabled = uncertain;
        submit.disabled = false;
        caption.textContent = uncertain ? 'Проверить отправку' : 'Отправить и закрыть';
        if (form.hidden === false && panel.open) submit.focus({ preventScroll: true });
      }
    });
  }, { once: true });
  frame.srcdoc = fields;
  document.body.appendChild(panel);

  return () => {
    if (panel.open) return;
    panel.showModal();
    launcher.setAttribute('aria-expanded', 'true');
    fit();
    view?.addEventListener('resize', fit);
    view?.addEventListener('scroll', fit);
    window.addEventListener('resize', fit);
  };
}
