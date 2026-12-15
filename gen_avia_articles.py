#!/usr/bin/env python3
"""Генерация 3 SEO-статей об авиаперевозках Грузия → Россия."""
import os, re
from pathlib import Path

from sync_home_blog import sync_home_blog

BASE = Path('/root/.openclaw/workspace/cargo-rapido-site')
DATE = '2026-11-30'

HEAD = """<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://cargorapido.com{canonical}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="https://cargorapido.com{canonical}">
  <meta property="og:type" content="article">
  <meta property="og:image" content="https://cargorapido.com/blog-avia.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="https://cargorapido.com/blog-avia.jpg">
  <meta name="google-site-verification" content="U4VPSdMvjvNSx8QubmIyhUwQPcS6y2hnZsIyLe6PMqM">
  <meta name="yandex-verification" content="8d6727b9489f571e">
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="manifest" href="/manifest.json">
  <meta name="theme-color" content="#1a237e">
  <script type="text/javascript">
   (function(m,e,t,r,i,k,a){{m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};
   m[i].l=1*new Date();
   for(var j=0;j<document.scripts.length;j++){{if(document.scripts[j].src===r){{return;}}}}
   k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)}}
   )(window, document, "script", "https://mc.yandex.ru/metrika/tag.js", "ym");
   ym(90606836, "init", {{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:true}});
  </script>
  <noscript><div><img src="https://mc.yandex.ru/watch/90606836" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-MLNDMC75');</script>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
  <link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"BlogPosting","headline":"{headline}","url":"https://cargorapido.com{canonical}","datePublished":"{date}","dateModified":"{date}","author":{{"@type":"Organization","name":"Cargo Rapido"}},"publisher":{{"@type":"Organization","name":"Cargo Rapido"}}}}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{{"@type":"ListItem","position":1,"name":"Главная","item":"https://cargorapido.com/"}},{{"@type":"ListItem","position":2,"name":"Блог","item":"https://cargorapido.com/poleznaya-informaciya/"}},{{"@type":"ListItem","position":3,"name":"{breadcrumb}","item":"https://cargorapido.com{canonical}"}}]}}</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MLNDMC75" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<header>
  <a href="/" class="logo"><img src="/logo.png" alt="Cargo Rapido" style="height:48px;width:auto;display:block;"></a>
  <button class="burger" onclick="toggleMenu()">☰</button>
  <nav class="header-nav" id="main-nav">
    <a href="/about/">О компании</a>
    <div class="dropdown">
      <a href="/nashi-uslugi/">Услуги ▾</a>
      <div class="dropdown-menu">
        <a href="/perevozka-kommercheskih-gruzov/">Коммерческие грузы</a>
        <a href="/perevozka-lichnyh-veshchej/">Личные вещи</a>
        <a href="/sbornyj-gruz/">Сборные грузы</a>
        <a href="/dostavka-v-evropu/">Доставка в Европу</a>
        <a href="/dostavka-posylok-pisem-i-dokumentov-po-vsemu-miru/">Посылки и документы</a>
        <a href="/perevozka-gruzov-pod-termorezhimom/">Термо-режим</a>
        <a href="/skladskie-uslugi/">Складские услуги</a>
        <a href="/brokerskie-uslugi/">Брокерские услуги</a>
        <a href="/fulfilment-wildberries/">Фулфилмент Wildberries</a>
        <a href="/perevozka-avtomobilya-na-avtovoze/">Перевозка автомобиля на автовозе</a>
        <a href="/perevozka-avtomobilya-na-evakuatore/">Перевозка автомобиля на эвакуаторе</a>
        <a href="/instrukciya-po-upakovke/">📦 Инструкция по упаковке</a>
      </div>
    </div>
    <a href="/poleznaya-informaciya/">Блог</a>
    <a href="/instrukciya-po-upakovke/">Упаковка грузов</a>
    <a href="/kontakty/">Контакты</a>
    <a href="https://wa.me/995568644615" class="nav-phone"><i class="fab fa-whatsapp" style="color:#25D366"></i> +995 568 644 615</a>
    <a href="https://t.me/CARGORAPIDO" target="_blank" class="nav-phone nav-cta">Заявка</a>
  </nav>
</header>
"""

HERO = """<section class="service-hero" style="background-size:cover;background-position:center center;background-image: url('/blog-avia.jpg')">
  <div class="service-hero-inner">
    <div class="service-hero-badge">✈️ Авиаперевозки · Cargo Rapido</div>
    <h1>{h1}</h1>
    <p>{subhead}</p>
  </div>
</section>
"""

CTA_BLOCK = """
<div class="article-cta-block">
  <h3>Рассчитать стоимость авиадоставки</h3>
  <p>Напишите нам — ответим за 5 минут и подберём оптимальный рейс.</p>
  <div class="article-cta-btns">
    <a href="https://wa.me/995568644615" target="_blank" class="article-cta-wa">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>
      WhatsApp
    </a>
    <a href="https://t.me/CARGORAPIDO" target="_blank" class="article-cta-tg">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg>
      Telegram
    </a>
  </div>
  <div class="article-share-btns">
    <span style="font-size:14px;color:#888;margin-right:8px;">Поделиться:</span>
    <button onclick="shareToTg()" class="share-btn share-tg">📢 Telegram</button>
    <button onclick="shareToWa()" class="share-btn share-wa">📱 WhatsApp</button>
    <button onclick="copyLink(this)" class="share-btn share-copy">🔗 Скопировать</button>
  </div>
</div>
<script>
function shareToTg() { window.open('https://t.me/share/url?url='+encodeURIComponent(location.href)+'&text='+encodeURIComponent(document.title),'_blank'); }
function shareToWa() { window.open('https://wa.me/?text='+encodeURIComponent(document.title+' '+location.href),'_blank'); }
function copyLink(btn) { navigator.clipboard.writeText(location.href).then(()=>{ btn.textContent='✅ Скопировано!'; setTimeout(()=>btn.textContent='🔗 Скопировать',2000); }); }
</script>
"""

SIDEBAR = """  <aside class="sidebar">
    <div class="sidebar-cta">
      <h4>Нужна авиадоставка?</h4>
      <p>Рассчитаем стоимость за 5 минут. Пн–Пт 10:30–17:30.</p>
      <a href="https://t.me/CARGORAPIDO" target="_blank">✈️ Telegram</a>
      <a href="https://wa.me/995568644615" target="_blank" style="background:#25D366">💬 WhatsApp</a>
    </div>
    <div class="sidebar-card">
      <h4>Авиаперевозки</h4>
      <ul>
        <li><a href="/poleznaya-informaciya/post/aviadostavka-iz-gruzii-v-rossiyu/">Авиадоставка в Россию</a></li>
        <li><a href="/poleznaya-informaciya/post/aviadostavka-lichnyh-veshchej-gruziya-rossiya/">Личные вещи авиа</a></li>
        <li><a href="/poleznaya-informaciya/post/aviadostavka-kommercheskih-gruzov-tbilisi-moskva/">Коммерческие грузы авиа</a></li>
        <li><a href="/poleznaya-informaciya/post/aviadostavka-gruzov-iz-gruzii-v-rossiyu-tarify-2026/">Тарифы авиа 2026</a></li>
      </ul>
    </div>
    <div class="sidebar-card">
      <h4>Другие услуги</h4>
      <ul>
        <li><a href="/perevozka-kommercheskih-gruzov/">Коммерческие грузы</a></li>
        <li><a href="/perevozka-lichnyh-veshchej/">Личные вещи</a></li>
        <li><a href="/sbornyj-gruz/">Сборные грузы</a></li>
        <li><a href="/dostavka-v-evropu/">Доставка в Европу</a></li>
        <li><a href="/brokerskie-uslugi/">Брокерские услуги</a></li>
      </ul>
    </div>
  </aside>
"""

FOOTER = """<section class="cta-banner">
  <h2>Нужна авиадоставка из Грузии в Россию?</h2>
  <p>Напишите нам — рассчитаем стоимость за 5 минут и оформим отправку.</p>
  <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
    <a href="https://t.me/CARGORAPIDO" target="_blank" class="btn-dark"><i class="fab fa-telegram"></i> Написать в Telegram</a>
    <a href="https://wa.me/995568644615" target="_blank" class="btn-green"><i class="fab fa-whatsapp"></i> WhatsApp</a>
  </div>
</section>
<footer>
  <div class="footer-grid">
    <div class="footer-brand">
      <div class="logo-wrap"><a href="/" class="logo"><img src="/logo.png" alt="Cargo Rapido" style="height:48px;width:auto;display:block;"></a></div>
      <p style="margin-top:16px;">Транспортно-логистическая компания. Грузоперевозки из Грузии в Россию, СНГ и Европу с 2014 года.</p>
      <p style="margin-top:12px;">Грузия, г. Тбилиси,<br>ул. Серго Закариадзе 5</p>
      <p style="margin-top:8px;">Пн–Пт 10:30–17:30</p>
    </div>
    <div class="footer-col">
      <h4>Услуги</h4>
      <ul>
        <li><a href="/perevozka-kommercheskih-gruzov/">Коммерческие грузы</a></li>
        <li><a href="/perevozka-lichnyh-veshchej/">Личные вещи</a></li>
        <li><a href="/dostavka-v-evropu/">Доставка в Европу</a></li>
        <li><a href="/dostavka-posylok-pisem-i-dokumentov-po-vsemu-miru/">Посылки и документы</a></li>
        <li><a href="/perevozka-gruzov-pod-termorezhimom/">Термо-режим</a></li>
        <li><a href="/skladskie-uslugi/">Склад</a></li>
        <li><a href="/brokerskie-uslugi/">Брокерские услуги</a></li>
        <li><a href="/fulfilment-wildberries/">Фулфилмент Wildberries</a></li>
        <li><a href="/perevozka-avtomobilya-na-avtovoze/">Перевозка автомобилей</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Компания</h4>
      <ul>
        <li><a href="/about/">О компании</a></li>
        <li><a href="/poleznaya-informaciya/">Блог</a></li>
        <li><a href="/instrukciya-po-upakovke/">Упаковка грузов</a></li>
        <li><a href="/kontakty/">Контакты</a></li>
      </ul>
    </div>
    <div class="footer-col">
      <h4>Контакты</h4>
      <ul>
        <li><a href="https://wa.me/995568644615">+995 568 644 615</a></li>
        <li><a href="https://t.me/CARGORAPIDO" target="_blank">Telegram</a></li>
        <li><a href="mailto:cargorapido.ge@gmail.com">Email</a></li>
        <li><a href="https://facebook.com/CargoRapido" target="_blank">Facebook</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <p>© 2026 Cargo Rapido. Все права защищены. <a href="/politika-konfidencialnosti/" style="color:rgba(255,255,255,0.5);text-decoration:none;">Политика конфиденциальности</a> · <a href="/usloviya-okazaniya-uslug/" style="color:rgba(255,255,255,0.5);text-decoration:none;">Условия услуг</a></p>
    <p><a href="/sitemap.xml" style="color:rgba(255,255,255,0.4);text-decoration:none;">Карта сайта</a></p>
  </div>
</footer>
<script src="/shared.js"></script>
</body>
</html>"""

# =====================================================================
# СТАТЬЯ 1: Авиадоставка личных вещей Грузия → Россия
# =====================================================================
ARTICLE_1_SLUG = 'aviadostavka-lichnyh-veshchej-gruziya-rossiya'
ARTICLE_1_META = {
    'title': 'Авиадоставка личных вещей из Грузии в Россию — быстро и безопасно',
    'desc': 'Авиадоставка личных вещей, одежды, подарков из Тбилиси в Москву и другие города России. Сроки от 2 дней. Таможенное оформление включено. Cargo Rapido.',
    'canonical': f'/poleznaya-informaciya/post/{ARTICLE_1_SLUG}/',
    'headline': 'Авиадоставка личных вещей из Грузии в Россию',
    'breadcrumb': 'Авиадоставка личных вещей',
    'date': DATE,
    'h1': 'Авиадоставка личных вещей из Грузии в Россию',
    'subhead': 'Одежда, подарки, личные вещи — из Тбилиси в любой город России за 2–4 дня.',
}

ARTICLE_1_BODY = f"""<div class="layout-two">
  <article class="article">
    <div class="content-body" style="padding:0">
      <p style="color:#888;font-size:14px;margin-bottom:24px;">📅 {DATE} · Cargo Rapido</p>

      <p>Если вы живёте или временно находитесь в Грузии и хотите отправить личные вещи в Россию — авиадоставка с Cargo Rapido позволяет сделать это быстро, без лишних хлопот. Одежда, обувь, косметика, книги, подарки, мелкая электроника — всё принимаем на отправку из нашего офиса в Тбилиси.</p>

      <h2>Какие личные вещи можно отправить авиа?</h2>
      <p>Мы принимаем любые личные вещи, не запрещённые к авиаперевозке:</p>
      <ul>
        <li>Одежда, обувь, аксессуары</li>
        <li>Косметика и парфюмерия (в заводской упаковке, без опасных жидкостей)</li>
        <li>Книги, документы, личные бумаги</li>
        <li>Подарки и сувениры</li>
        <li>Нескоропортящиеся продукты питания (с учётом ограничений)</li>
        <li>Мелкая электроника — при индивидуальном согласовании</li>
      </ul>
      <div class="info-box"><p>⚠️ Не принимаем: алкоголь, табачные изделия, лекарства/БАДы, изделия из драгоценных металлов, power bank. Если сомневаетесь — уточните у менеджера перед отправкой.</p></div>

      <h2>Как работает авиадоставка личных вещей?</h2>
      <ol>
        <li><strong>Вы привозите вещи в наш офис</strong> в Тбилиси (ул. Серго Закариадзе, 5) или мы организуем забор.</li>
        <li><strong>Упаковываем</strong> — если нужно, помогаем с упаковкой на месте.</li>
        <li><strong>Оформляем документы</strong> — таможенная декларация для личных вещей.</li>
        <li><strong>Отправляем авиарейсом</strong> — Тбилиси → Москва или другой город России.</li>
        <li><strong>Доставляем получателю</strong> — до пункта выдачи или до адреса.</li>
      </ol>

      <h2>Сроки авиадоставки</h2>
      <p>Авиадоставка личных вещей из Тбилиси занимает значительно меньше времени по сравнению с наземным маршрутом через Верхний Ларс:</p>
      <ul>
        <li><strong>Тбилиси → Москва:</strong> 2–3 рабочих дня</li>
        <li><strong>Тбилиси → Санкт-Петербург:</strong> 3–4 рабочих дня</li>
        <li><strong>Тбилиси → другие города России:</strong> 3–5 рабочих дней</li>
      </ul>
      <p>Для сравнения: наземная доставка через КПП занимает 7–12 дней в зависимости от региона. Если вещи нужны срочно — авиа явно выигрывает.</p>

      <h2>Авиа vs наземная: когда выбирать авиадоставку?</h2>
      <p>Авиадоставка личных вещей подходит в таких ситуациях:</p>
      <ul>
        <li>Нужно доставить вещи к определённой дате (праздник, событие)</li>
        <li>Небольшой объём — несколько коробок или чемодан</li>
        <li>Ценные вещи, которые вы хотите получить быстро</li>
        <li>Нет желания ждать 2 недели наземной доставки</li>
      </ul>
      <p>Наземная доставка выгоднее по цене при больших объёмах — от 20–30 кг и более. Для небольших партий до 15–20 кг разница в стоимости обычно оправдывается скоростью.</p>

      <h2>Таможенное оформление</h2>
      <p>Личные вещи для собственного использования ввозятся в Россию без уплаты пошлин — если стоимость не превышает установленных норм и содержимое не предназначено для продажи. Мы оформляем все необходимые документы и берём на себя взаимодействие с таможней.</p>
      <div class="info-box"><p>✅ Для личных вещей не нужен коммерческий инвойс или экспортная декларация. Просто опишите содержимое и примерную стоимость — остальное сделаем мы.</p></div>

      <h2>Как сдать вещи на отправку?</h2>
      <p>Принимаем вещи в нашем офисе в Тбилиси: <strong>ул. Серго Закариадзе, 5</strong>, понедельник–пятница с 10:30 до 17:30.</p>
      <p>Если планируете приехать — пожалуйста, предупредите менеджера за 30 минут: <strong>+995 568 644 615 (WhatsApp)</strong>.</p>
      <p>Также возможен забор вещей с вашего адреса в Тбилиси — за дополнительную плату.</p>

      <h2>Что нужно для оформления?</h2>
      <ul>
        <li>ФИО отправителя и получателя</li>
        <li>Телефон получателя</li>
        <li>Адрес доставки в России</li>
        <li>Перечень и примерная стоимость вещей</li>
      </ul>
      <p>Стоимость рассчитывается индивидуально — зависит от веса, объёма и маршрута. Напишите нам, и менеджер назовёт точную цену в течение нескольких минут.</p>

      {CTA_BLOCK}
    </div>
  </article>
{SIDEBAR}
</div>
"""

# =====================================================================
# СТАТЬЯ 2: Авиадоставка коммерческих грузов Тбилиси → Москва
# =====================================================================
ARTICLE_2_SLUG = 'aviadostavka-kommercheskih-gruzov-tbilisi-moskva'
ARTICLE_2_META = {
    'title': 'Авиадоставка коммерческих грузов из Тбилиси в Москву — сроки и оформление',
    'desc': 'Авиадоставка коммерческих грузов из Тбилиси в Москву и регионы России. Таможенное оформление, экспортная декларация, сроки 2–4 дня. Cargo Rapido.',
    'canonical': f'/poleznaya-informaciya/post/{ARTICLE_2_SLUG}/',
    'headline': 'Авиадоставка коммерческих грузов из Тбилиси в Москву',
    'breadcrumb': 'Коммерческие грузы авиа',
    'date': DATE,
    'h1': 'Авиадоставка коммерческих грузов из Тбилиси в Москву',
    'subhead': 'Товары для бизнеса, срочные партии, B2B-поставки — авиарейсом из Тбилиси за 2–4 дня.',
}

ARTICLE_2_BODY = f"""<div class="layout-two">
  <article class="article">
    <div class="content-body" style="padding:0">
      <p style="color:#888;font-size:14px;margin-bottom:24px;">📅 {DATE} · Cargo Rapido</p>

      <p>Авиадоставка коммерческих грузов из Тбилиси в Москву — это выбор, когда скорость важнее стоимости. Cargo Rapido организует отправку товарных партий, образцов, срочных запчастей и B2B-поставок авиарейсом с полным таможенным оформлением.</p>

      <h2>Какие коммерческие грузы мы доставляем авиа?</h2>
      <ul>
        <li>Образцы товаров для презентаций и тендеров</li>
        <li>Срочные запчасти и комплектующие</li>
        <li>Текстиль, одежда, аксессуары</li>
        <li>Косметика и парфюмерия</li>
        <li>Продукты питания (с учётом санитарных требований)</li>
        <li>Грузинские товары: вино, минеральная вода, специи — при наличии необходимых сертификатов</li>
        <li>Мелкосерийные партии любых непрограниченных товаров</li>
      </ul>
      <div class="info-box"><p>⚠️ Опасные грузы, литий-ионные аккумуляторы, крупногабаритные машины и оборудование — индивидуально. Уточните у менеджера перед подачей заявки.</p></div>

      <h2>Особенности таможни при авиа-экспорте из Грузии</h2>
      <p>При вывозе коммерческого груза из Грузии в Россию авиарейсом требуется:</p>
      <ul>
        <li><strong>Экспортная декларация (Грузия):</strong> оформляется нашим брокером при отправке из Тбилиси.</li>
        <li><strong>Инвойс и упаковочный лист:</strong> необходимы для таможенного контроля на обеих сторонах.</li>
        <li><strong>Импортная декларация (Россия):</strong> при превышении норм беспошлинного ввоза или при коммерческом характере груза — стоимость оформления рассчитывается отдельно.</li>
        <li><strong>Сертификаты:</strong> для отдельных категорий товаров (продукты питания, косметика) могут потребоваться сертификаты соответствия ЕАЭС.</li>
      </ul>
      <p>Мы берём на себя весь документооборот — вам не нужно разбираться в таможенных процедурах самостоятельно.</p>

      <h2>Сроки авиадоставки Тбилиси → Москва</h2>
      <ul>
        <li><strong>Тбилиси → Москва (Шереметьево / Домодедово):</strong> 2–3 рабочих дня</li>
        <li><strong>Тбилиси → Санкт-Петербург (Пулково):</strong> 3–4 рабочих дня</li>
        <li><strong>Тбилиси → регионы России:</strong> 3–5 рабочих дней</li>
      </ul>
      <p>Для сравнения: наземная доставка через КПП «Верхний Ларс» занимает 7–14 дней — и это без учёта возможных задержек на границе. При срочных поставках авиа — единственный надёжный вариант.</p>

      <h2>Когда выгодна авиадоставка для бизнеса?</h2>
      <ul>
        <li>Срочный заказ клиента, который нельзя ждать</li>
        <li>Образцы для переговоров или выставки</li>
        <li>Восполнение стока при дефиците товара в России</li>
        <li>Сезонные товары (когда промедление = упущенная выручка)</li>
        <li>Дорогостоящие товары, где страховка стоит меньше потерь от задержки</li>
      </ul>

      <h2>Расчёт стоимости: что влияет на цену?</h2>
      <p>Стоимость авиадоставки коммерческого груза рассчитывается индивидуально и зависит от:</p>
      <ul>
        <li>Фактического и объёмного веса (берётся большее из двух)</li>
        <li>Типа и категории товара</li>
        <li>Маршрута и аэропорта назначения</li>
        <li>Срочности (стандарт или экспресс)</li>
        <li>Необходимости дополнительных услуг: страховки, специальной упаковки, сертификации</li>
      </ul>
      <p>Напишите нам с описанием груза — рассчитаем точную стоимость в течение 15 минут.</p>

      <h2>Как оформить заявку?</h2>
      <p>Для расчёта стоимости подготовьте:</p>
      <ul>
        <li>Наименование товара и его описание</li>
        <li>Вес (брутто) и габариты в упакованном виде</li>
        <li>Оценочная стоимость (в $ или €)</li>
        <li>Город назначения в России</li>
        <li>Желаемые сроки доставки</li>
      </ul>
      <p>Принимаем грузы в офисе Тбилиси: <strong>ул. Серго Закариадзе, 5</strong>, Пн–Пт 10:30–17:30. Если планируете привезти груз — предупредите менеджера за 30 минут: <strong>+995 568 644 615 (WhatsApp)</strong>.</p>

      {CTA_BLOCK}
    </div>
  </article>
{SIDEBAR}
</div>
"""

# =====================================================================
# СТАТЬЯ 3: Тарифы и сроки авиаперевозок Грузия → Россия 2026
# =====================================================================
ARTICLE_3_SLUG = 'aviadostavka-gruzov-iz-gruzii-v-rossiyu-tarify-2026'
ARTICLE_3_META = {
    'title': 'Авиадоставка из Грузии в Россию: тарифы и сроки 2026',
    'desc': 'Актуальные тарифы авиадоставки грузов из Грузии (Тбилиси) в Россию в 2026 году. Сравнение с наземной доставкой, таможня, документы. Cargo Rapido.',
    'canonical': f'/poleznaya-informaciya/post/{ARTICLE_3_SLUG}/',
    'headline': 'Авиадоставка из Грузии в Россию: тарифы и сроки 2026',
    'breadcrumb': 'Тарифы авиадоставки 2026',
    'date': DATE,
    'h1': 'Авиадоставка грузов из Грузии в Россию: тарифы, сроки и что нужно знать в 2026 году',
    'subhead': 'Полный гайд по авиаперевозкам Тбилиси → Россия: от расчёта стоимости до таможни.',
}

ARTICLE_3_BODY = f"""<div class="layout-two">
  <article class="article">
    <div class="content-body" style="padding:0">
      <p style="color:#888;font-size:14px;margin-bottom:24px;">📅 {DATE} · Cargo Rapido</p>

      <p>В 2026 году авиадоставка грузов из Грузии в Россию стала одним из востребованных способов отправки — особенно для срочных партий, личных вещей и ценных товаров. В этом гайде разбираем актуальные тарифы, сроки, сравниваем с наземной доставкой и объясняем таможенные нюансы.</p>

      <h2>Как формируется стоимость авиадоставки?</h2>
      <p>Авиатариф рассчитывается по <strong>оплачиваемому весу</strong> — это большее из двух значений:</p>
      <ul>
        <li><strong>Фактический вес</strong> — реальный вес груза в кг</li>
        <li><strong>Объёмный вес</strong> — рассчитывается по формуле: Д × Ш × В (в см) ÷ 5000</li>
      </ul>
      <p>Пример: коробка 60 × 40 × 40 см при фактическом весе 5 кг даёт объёмный вес 19,2 кг. Тариф будет применён к 19,2 кг. Именно поэтому при авиа важно упаковывать максимально компактно и плотно.</p>

      <h2>Сроки авиадоставки из Тбилиси в Россию</h2>
      <table style="width:100%;border-collapse:collapse;margin:16px 0;">
        <tr style="background:#f5f5f5;">
          <th style="padding:10px;text-align:left;border:1px solid #e0e0e0;">Маршрут</th>
          <th style="padding:10px;text-align:left;border:1px solid #e0e0e0;">Срок</th>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Тбилиси → Москва</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">2–3 рабочих дня</td>
        </tr>
        <tr style="background:#f9f9f9;">
          <td style="padding:10px;border:1px solid #e0e0e0;">Тбилиси → Санкт-Петербург</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">3–4 рабочих дня</td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Тбилиси → Екатеринбург, Новосибирск</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">3–5 рабочих дней</td>
        </tr>
        <tr style="background:#f9f9f9;">
          <td style="padding:10px;border:1px solid #e0e0e0;">Тбилиси → Краснодар, Ростов-на-Дону</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">2–4 рабочих дня</td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Тбилиси → регионы Сибири, Дальний Восток</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">4–6 рабочих дней</td>
        </tr>
      </table>
      <p><em>Сроки указаны с момента принятия груза в офисе Тбилиси. Рабочие дни — Пн–Пт.</em></p>

      <h2>Авиа vs наземная доставка: сравнение</h2>
      <table style="width:100%;border-collapse:collapse;margin:16px 0;">
        <tr style="background:#1a237e;color:white;">
          <th style="padding:10px;text-align:left;border:1px solid #3949ab;">Параметр</th>
          <th style="padding:10px;text-align:left;border:1px solid #3949ab;">✈️ Авиа</th>
          <th style="padding:10px;text-align:left;border:1px solid #3949ab;">🚛 Наземная</th>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Срок (Тбилиси → Москва)</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">2–3 дня</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">7–9 дней</td>
        </tr>
        <tr style="background:#f9f9f9;">
          <td style="padding:10px;border:1px solid #e0e0e0;">Стоимость (до 10 кг)</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Выше</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">От 160 лари</td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Стоимость (50+ кг)</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Индивидуально</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">16 лари/кг</td>
        </tr>
        <tr style="background:#f9f9f9;">
          <td style="padding:10px;border:1px solid #e0e0e0;">Надёжность</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Высокая</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Высокая</td>
        </tr>
        <tr>
          <td style="padding:10px;border:1px solid #e0e0e0;">Таможня</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Включена</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Включена</td>
        </tr>
        <tr style="background:#f9f9f9;">
          <td style="padding:10px;border:1px solid #e0e0e0;">Лучше подходит для</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Срочных, лёгких, ценных</td>
          <td style="padding:10px;border:1px solid #e0e0e0;">Тяжёлых, крупных партий</td>
        </tr>
      </table>

      <h2>Таможенные нюансы в 2026 году</h2>
      <h3>Личные вещи</h3>
      <p>Физические лица могут ввозить в Россию личные вещи без уплаты таможенных пошлин при соблюдении норм: суммарная стоимость до €1 000 и вес до 31 кг на одну посылку. При превышении — уплачивается пошлина 15% от суммы превышения.</p>

      <h3>Коммерческие грузы</h3>
      <p>При экспорте коммерческих товаров из Грузии авиарейсом необходима <strong>экспортная таможенная декларация</strong>. В России — импортное таможенное оформление с уплатой пошлин и НДС согласно коду ТН ВЭД товара.</p>
      <div class="info-box"><p>💡 Cargo Rapido предоставляет <a href="/brokerskie-uslugi/">брокерские услуги</a> — мы оформляем экспортную декларацию, инвойс и все сопроводительные документы. Вам не нужно взаимодействовать с таможней самостоятельно.</p></div>

      <h2>Что нельзя отправить авиа?</h2>
      <ul>
        <li>Алкоголь и табачная продукция</li>
        <li>Лекарства, БАДы, витамины (в сборной посылке)</li>
        <li>Power bank и другие литий-ионные аккумуляторы (отдельная перевозка — уточнять)</li>
        <li>Опасные грузы класса IATA</li>
        <li>Скоропортящиеся продукты без специальной тары</li>
        <li>Ювелирные изделия из драгоценных металлов (в сборной посылке)</li>
      </ul>

      <h2>Как получить расчёт стоимости?</h2>
      <p>Укажите нам:</p>
      <ul>
        <li>Что отправляете (описание содержимого)</li>
        <li>Вес и примерные габариты упаковки</li>
        <li>Город назначения в России</li>
        <li>Нужна ли доставка до адреса или самовывоз</li>
      </ul>
      <p>Менеджер рассчитает стоимость и сообщит ближайшую дату отправки. Принимаем грузы в офисе: <strong>ул. Серго Закариадзе, 5, Тбилиси</strong>, Пн–Пт 10:30–17:30. Если едете — предупредите за 30 минут: <strong>+995 568 644 615 (WhatsApp)</strong>.</p>

      {CTA_BLOCK}
    </div>
  </article>
{SIDEBAR}
</div>
"""


def build_page(meta, body):
    head = HEAD.format(**meta)
    hero = HERO.format(**meta)
    return head + hero + body + FOOTER


def write_article(slug, meta, body):
    path = BASE / 'poleznaya-informaciya' / 'post' / slug / 'index.html'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_page(meta, body), encoding='utf-8')
    print(f'✅ Written: {path}')


# --- Генерируем все 3 статьи ---
write_article(ARTICLE_1_SLUG, ARTICLE_1_META, ARTICLE_1_BODY)
write_article(ARTICLE_2_SLUG, ARTICLE_2_META, ARTICLE_2_BODY)
write_article(ARTICLE_3_SLUG, ARTICLE_3_META, ARTICLE_3_BODY)

# --- Добавляем 3 карточки в начало блога ---
BLOG_INDEX = BASE / 'poleznaya-informaciya' / 'index.html'
content = BLOG_INDEX.read_text(encoding='utf-8')

NEW_CARDS = f"""    <article class="blog-card">
      <a href="/poleznaya-informaciya/post/{ARTICLE_3_SLUG}/" class="blog-card-link-wrap">
        <div class="blog-card-img" style="background-image:url('/blog-avia.jpg')"></div>
        <div class="blog-card-body">
          <div class="blog-card-date">{DATE}</div>
          <h2 class="blog-card-title">Авиадоставка из Грузии в Россию: тарифы, сроки и таможня в 2026 году</h2>
          <p class="blog-card-desc">Полный гайд по авиаперевозкам Тбилиси → Россия: расчёт стоимости, сравнение с наземной доставкой, таможенные нормы.</p>
          <span class="blog-card-link">Читать →</span>
        </div>
      </a>
    </article>
    <article class="blog-card">
      <a href="/poleznaya-informaciya/post/{ARTICLE_2_SLUG}/" class="blog-card-link-wrap">
        <div class="blog-card-img" style="background-image:url('/blog-avia.jpg')"></div>
        <div class="blog-card-body">
          <div class="blog-card-date">{DATE}</div>
          <h2 class="blog-card-title">Авиадоставка коммерческих грузов из Тбилиси в Москву: оформление и сроки</h2>
          <p class="blog-card-desc">Как отправить товарную партию, образцы или срочный груз из Тбилиси в Москву авиарейсом. Таможня и документы — под ключ.</p>
          <span class="blog-card-link">Читать →</span>
        </div>
      </a>
    </article>
    <article class="blog-card">
      <a href="/poleznaya-informaciya/post/{ARTICLE_1_SLUG}/" class="blog-card-link-wrap">
        <div class="blog-card-img" style="background-image:url('/blog-avia.jpg')"></div>
        <div class="blog-card-body">
          <div class="blog-card-date">{DATE}</div>
          <h2 class="blog-card-title">Авиадоставка личных вещей из Грузии в Россию: быстро и безопасно</h2>
          <p class="blog-card-desc">Одежда, подарки, косметика, книги — из Тбилиси в любой город России за 2–4 дня. Таможенное оформление включено.</p>
          <span class="blog-card-link">Читать →</span>
        </div>
      </a>
    </article>
"""

# Вставляем после первого <div class="blog-grid"> или аналога
marker = '<article class="blog-card">'
if marker in content and NEW_CARDS not in content:
    content = content.replace(marker, NEW_CARDS + '    ' + marker, 1)
    BLOG_INDEX.write_text(content, encoding='utf-8')
    print('✅ Blog index updated with 3 new cards')
else:
    print('⚠️  Blog index marker not found or already updated')

sync_home_blog(BASE)

# --- Добавляем в sitemap.xml ---
SITEMAP = BASE / 'sitemap.xml'
sitemap = SITEMAP.read_text(encoding='utf-8')

NEW_URLS = f"""  <url><loc>https://cargorapido.com/poleznaya-informaciya/post/{ARTICLE_1_SLUG}/</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>
  <url><loc>https://cargorapido.com/poleznaya-informaciya/post/{ARTICLE_2_SLUG}/</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>
  <url><loc>https://cargorapido.com/poleznaya-informaciya/post/{ARTICLE_3_SLUG}/</loc><lastmod>{DATE}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>
"""

if ARTICLE_1_SLUG not in sitemap:
    sitemap = sitemap.replace('</urlset>', NEW_URLS + '</urlset>')
    SITEMAP.write_text(sitemap, encoding='utf-8')
    print('✅ sitemap.xml updated')
else:
    print('⚠️  Sitemap already has these URLs')

print('\nDone! 3 articles created.')
