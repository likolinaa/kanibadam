# Сухофрукты из Таджикистана

Набросок сайта. Страница лежит в `dist/`.

## Хостинг и сборка

С 19.12.2026 сайт на Vercel (проект tajikfruit): коммит в `main` выкладывается сам, Vercel отдаёт папку `dist/` (`vercel.json`).
`middleware.js` в корне считает людей и ботов на сервере и шлёт их в GA «Artifact — AI bots» (хост tajikfruit.com).

После правки страниц, по порядку:
1. `python3 src/pages.py` и генераторы статей — по необходимости;
   затем `python3 src/build_catalog.py`: каталог фасовки (фото в `dist/img/cat/`, данные в `src/catalog.py`) на русской главной и стили в `site.css`;
2. `python3 src/track.py` — учёт кликов в WhatsApp, почту и телефон (события GA и цели Метрики) и Vercel Web Analytics на каждой странице;
3. `python3 src/bust.py` — версии у css и js.
