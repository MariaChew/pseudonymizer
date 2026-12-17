---
marp: true
theme: default
paginate: true
header: 'Сервис псевдонимизации ПДн'
footer: '[github.com/MariaChew/pseudonymizer](https://github.com/MariaChew/pseudonymizer)'
style: |
  section {
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
    background: #ffffff;
    color: #1a1a1a;
    font-size: 24px;
    line-height: 1.5;
    padding: 50px 40px 40px;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }
  section.lead {
    text-align: center;
    justify-content: center;
    height: 100%;
    background: linear-gradient(135deg, #4338ca 0%, #7e22ce 100%);
    color: #ffffff;
  }
  section.lead h1 {
    font-size: 2.5em;
    margin-bottom: 0.3em;
    font-weight: 700;
    color: #ffffff;
  }
  section.lead h2 {
    color: #ffffff;
    border: none;
  }
  section.lead p { font-size: 1.1em; opacity: 0.95; }
  section.lead strong { color: #fde68a; }

  /* шапка и подвал закреплены по краям и не мешают заголовку */
  header, footer {
    position: absolute;
    left: 40px;
    right: 40px;
    font-size: 20px;
    line-height: 1.2;
    color: #9096a2;
    font-style: italic;
  }
  header { top: 12px; }
  footer { bottom: 12px; }
  section.lead header,
  section.lead footer { color: rgba(255, 255, 255, 0.9); }
    /* Стили для ссылки в подвале */
  footer a {
    color: inherit;
    text-decoration: none;
  }
  footer a:hover {
    text-decoration: underline;
  }

  h1, h2, h3 { color: #1a1a1a; margin-bottom: 0.4em; font-weight: 600; }
  h1 { font-size: 1.8em; }
  h2 {
    font-size: 1.4em;
    color: #667eea;
    border-bottom: 2px solid #667eea;
    padding-bottom: 0.15em;
    margin-top: 0;
  }
  h3 { 
    font-size: 1.1em; 
    color: #555; 
    margin-top: 0;
  }
  .columns {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 25px;
    align-items: start;
  }
  .cols-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    align-items: start;
  }
  .f1-high { color: #16a34a; font-weight: 700; }
  .f1-low  { color: #dc2626; font-weight: 700; }
  .metric-box {
    background: #f8f9fa;
    padding: 18px;
    border-radius: 8px;
    border-left: 4px solid #667eea;
    margin: 12px 0;
  }
  table { width: 100%; border-collapse: collapse; font-size: 0.85em; margin: 10px 0; }
  th, td { padding: 8px 10px; border-bottom: 1px solid #e0e0e0; text-align: left; }
  th { background: #f0f0f0; color: #667eea; font-weight: 600; }
  code {
    background: #f0f0f0;
    padding: 2px 6px;
    border-radius: 4px;
    color: #667eea;
    font-family: 'Consolas', 'Monaco', monospace;
    font-size: 0.9em;
  }
  pre { background: #f8f9fa; padding: 12px; border-radius: 6px; font-size: 0.85em; }
  pre code { background: transparent; padding: 0; color: #1a1a1a; }
  ul { margin-bottom: 0.4em; }
  li { margin-bottom: 0.2em; font-size: 0.95em; }
  strong { color: #667eea; }

  /* --- плотная вёрстка для перегруженных слайдов --- */
  section.compact { font-size: 22px; line-height: 1.35; }
  section.compact h2 { font-size: 1.3em; margin-bottom: 0.2em; }
  section.compact h3 { font-size: 1em; margin-bottom: 0.3em; }
  section.compact p { margin: 0.3em 0; }
  section.compact li { margin-bottom: 0.08em; line-height: 1.3; }
  section.compact pre {
    font-size: 0.7em;
    padding: 10px;
    line-height: 1.28;
    margin: 6px 0;
  }
  section.compact table { font-size: 0.76em; margin: 6px 0; }
  section.compact th, section.compact td { padding: 4px 8px; }
  section.compact .metric-box { padding: 12px 14px; margin: 8px 0; }
  section.compact .columns { gap: 20px; }

  /* --- демонстрация псевдонимизации (слайд 01) --- */
  .demo {
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    gap: 16px;
    align-items: stretch;
    margin: 18px 0 12px;
  }
  .demo-card {
    border-radius: 10px;
    padding: 12px 16px 14px;
    border-left: 4px solid;
    font-size: 1em;
    line-height: 1.45;
    box-shadow: 0 1px 3px rgba(26, 26, 26, 0.06);
  }
  .demo-card p { margin: 0; }
  .demo-before {
    background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
    border-left-color: #ef4444;
  }
  .demo-after {
    background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%);
    border-left-color: #4338ca;
  }
  .demo-label {
    font-size: 0.65em;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-bottom: 6px;
  }
  .demo-label::before {
    content: '';
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    margin-right: 7px;
    background: currentColor;
    vertical-align: middle;
  }
  .demo-before .demo-label { color: #b91c1c; }
  .demo-after  .demo-label { color: #4338ca; }
  .pii {
    background: #fecaca;
    color: #991b1b;
    padding: 1px 6px;
    border-radius: 4px;
    font-weight: 600;
    white-space: nowrap;
  }
  .token {
    background: #4338ca;
    color: #ffffff;
    padding: 1px 7px;
    border-radius: 4px;
    font-family: 'Consolas', 'Monaco', monospace;
    font-weight: 700;
    white-space: nowrap;
  }
  .demo-arrow {
    align-self: center;
    width: 46px;
    height: 46px;
    border-radius: 50%;
    background: #eef2ff;
    color: #4338ca;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3em;
    font-weight: 700;
    line-height: 1;
  }

  /* Слайд 4 */
  .arch {
    width: 100%;
    max-width: 1000px;
    margin: 6px auto 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
  }
  .arch-node {
    padding: 10px 26px;
    border-radius: 10px;
    border: 1.5px solid;
    font-size: 0.8em;
    font-weight: 600;
    line-height: 1.2;
    background: #ffffff;
    box-shadow: 0 2px 6px rgba(26, 26, 26, 0.06);
    white-space: nowrap;
  }
  .arch-user { color: #4338ca; border-color: #a5b4fc; background: #eef2ff; }
  .arch-api  { color: #7e22ce; border-color: #d8b4fe; background: #faf5ff; }

  /* «шины» запрос / ответ между узлами */
  .arch-link {
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
    margin: 1px 0;
  }
  .arch-chip {
    font-size: 0.58em;
    padding: 3px 11px;
    border-radius: 999px;
    border: 1px solid #e2e5f0;
    background: #f5f6fa;
    color: #4b5563;
    line-height: 1.3;
    white-space: nowrap;
  }
  .arch-chip.req { color: #4338ca; border-color: #c7d0f5; background: #eef2ff; }
  .arch-chip.res { color: #7e22ce; border-color: #ddd6fe; background: #f5f3ff; }

  /* subgraph «Сервис» */
  .arch-service {
    width: 100%;
    position: relative;
    margin-top: 12px;
    padding: 18px 20px 14px;
    border: 2px dashed #b9c0e8;
    border-radius: 14px;
    background: linear-gradient(180deg, #fbfcff 0%, #f4f6ff 100%);
  }
  .arch-service-title {
    position: absolute;
    top: -11px;
    left: 50%;
    transform: translateX(-50%);
    padding: 0 10px;
    background: #ffffff;
    color: #4338ca;
    font-size: 0.6em;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    white-space: nowrap;
  }
  .arch-flow { display: flex; align-items: stretch; gap: 10px; }
  .arch-step {
    flex: 1 1 0;
    min-width: 0;
    padding: 9px 10px;
    border: 1.5px solid #d3d7e6;
    border-radius: 9px;
    background: #ffffff;
    text-align: center;
    font-size: 0.72em;
    line-height: 1.25;
  }
  .arch-step strong { display: block; font-weight: 600; color: #1a1a1a; }
  .arch-step small {
    display: block;
    margin-top: 2px;
    color: #7a8094;
    font-size: 0.82em;
  }
  .arch-step.model {
    border-color: #4338ca;
    background: #eef2ff;
    box-shadow: 0 0 0 3px rgba(67, 56, 202, 0.08);
  }
  .arch-step.model strong { color: #4338ca; }
  .arch-arrow {
    align-self: center;
    color: #4338ca;
    font-weight: 700;
    font-size: 0.9em;
    line-height: 1;
  }

  /* пунктирные связи: MLflow → модель и сервис → логи */
  .arch-connectors {
    width: 100%;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    justify-items: center;
    align-items: center;
    height: 46px;
  }
  .arch-conn {
    display: flex;
    align-items: center;
    gap: 9px;
    font-size: 0.56em;
    font-style: italic;
    color: #8b90a3;
  }
  .arch-conn .dash {
    position: relative;
    width: 0;
    height: 30px;
    border-left: 2px dashed #b9c0e8;
  }
  .arch-conn .dash::after {
    content: '';
    position: absolute;
    left: 50%;
    width: 0;
    height: 0;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
  }
  .arch-conn.up .dash::after {
    top: -1px;
    transform: translate(-50%, -100%);
    border-bottom: 6px solid #b9c0e8;
  }
  .arch-conn.down .dash::after {
    bottom: -1px;
    transform: translate(-50%, 100%);
    border-top: 6px solid #b9c0e8;
  }

  /* нижние карточки */
  .arch-cards {
    width: 100%;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
  }
  .arch-card {
    position: relative;
    padding: 14px 14px 12px;
    border: 1.5px dashed #d3d7e6;
    border-radius: 12px;
    background: #fbfbfe;
  }
  .arch-card-title {
    position: absolute;
    top: -9px;
    left: 16px;
    padding: 0 8px;
    background: #ffffff;
    color: #667eea;
    font-size: 0.56em;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    white-space: nowrap;
  }
  .arch-ml-flow { display: flex; align-items: center; gap: 8px; }
  .arch-ml-flow .arch-mini { flex: 1 1 0; min-width: 0; }
  .arch-mini {
    padding: 7px 6px;
    border: 1.5px solid #d3d7e6;
    border-radius: 8px;
    background: #ffffff;
    text-align: center;
    font-size: 0.64em;
    line-height: 1.2;
    color: #1a1a1a;
  }
  .arch-mini.store {
    font-family: 'Consolas', 'Monaco', monospace;
    font-weight: 700;
    font-size: 0.6em;
    color: #4338ca;
    background: #eef2ff;
    border-color: #c7d0f5;
  }
  .arch-mon {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
  }
  .arch-mon .arch-mini { flex: none; padding: 7px 34px; }
  .arch-caption {
    text-align: center;
    font-size: 0.56em;
    font-style: italic;
    color: #8b90a3;
  }
  .arch-note {
    max-width: 1000px;
    margin: 10px auto 0;
    text-align: center;
    font-size: 0.6em;
    line-height: 1.4;
    color: #8b90a3;
  }

    /* --- типы ПДн: таблица 4 семейств (слайд 03) --- */
  .pii-table {
    display: grid;
    grid-template-columns: 1fr 1.45fr 1.15fr 1.75fr;
    margin-top: 10px;
    border: 1.5px solid #d3d7e6;
    border-radius: 12px;
    overflow: hidden;
    background: #ffffff;
  }
  .pii-col {
    display: flex;
    flex-direction: column;
    border-right: 1px solid #e5e7f0;
  }
  .pii-col:last-child { border-right: none; }

  .pii-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 6px 10px;
    font-size: 0.68em;
    font-weight: 700;
    letter-spacing: 0.05em;
    line-height: 1.2;
    text-transform: uppercase;
    color: #ffffff;
    white-space: nowrap;
  }
  .pii-head .count {
    padding: 0 7px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.25);
    font-size: 0.9em;
    letter-spacing: 0;
  }
  .pii-col.person    .pii-head { background: #4338ca; }
  .pii-col.location  .pii-head { background: #0e7490; }
  .pii-col.contacts  .pii-head { background: #7e22ce; }
  .pii-col.documents .pii-head { background: #b45309; }

  .pii-body {
    display: flex;
    flex-wrap: wrap;
    align-content: flex-start;
    gap: 4px 6px;
    padding: 8px 9px;
    flex: 1 1 auto;
    line-height: 1.3;
    background: #ffffff;
  }
  .pii-body code {
    padding: 1px 6px;
    border-radius: 4px;
    font-family: 'Consolas', 'Monaco', monospace;
    font-size: 0.8em;
    font-weight: 600;
    white-space: nowrap;
  }
  .pii-col.person    .pii-body code { color: #3730a3; background: #eef2ff; }
  .pii-col.location  .pii-body code { color: #0e7490; background: #ecfeff; }
  .pii-col.contacts  .pii-body code { color: #7e22ce; background: #faf5ff; }
  .pii-col.documents .pii-body code { color: #b45309; background: #fffbeb; }

  .ai-flow {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    margin: 6px 0 14px;
    flex-wrap: wrap;
  }
  .ai-flow-node {
    padding: 7px 13px;
    border-radius: 10px;
    font-size: 0.7em;
    font-weight: 600;
    line-height: 1.2;
    border: 1.5px solid #d3d7e6;
    background: #f8f9fc;
    color: #4b5563;
    white-space: nowrap;
    box-shadow: 0 1px 3px rgba(26, 26, 26, 0.05);
  }
  .ai-flow-ai {
    background: #faf5ff;
    border-color: #d8b4fe;
    color: #7e22ce;
  }
  .ai-flow-human {
    background: #eef2ff;
    border-color: #a5b4fc;
    color: #4338ca;
  }
  .ai-flow-done {
    background: #ecfdf5;
    border-color: #6ee7b7;
    color: #047857;
  }
  .ai-flow-arrow {
    color: #a5b4fc;
    font-weight: 700;
    font-size: 0.9em;
  }

  .ai-grid {
    display: grid;
    grid-template-columns: 1fr 70px 1fr;
    gap: 0;
    align-items: stretch;
    margin: 4px 0 14px;
  }
  .ai-card {
    border-radius: 14px;
    padding: 14px 16px 12px;
    border: 1.5px solid;
    display: flex;
    flex-direction: column;
  }
  .ai-ai {
    background: linear-gradient(160deg, #faf5ff 0%, #f3e8ff 100%);
    border-color: #d8b4fe;
  }
  .ai-team {
    background: linear-gradient(160deg, #eef2ff 0%, #e0e7ff 100%);
    border-color: #a5b4fc;
  }
  .ai-card-head {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
  }
  .ai-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25em;
    flex-shrink: 0;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.12);
  }
  .ai-ai .ai-icon   { background: linear-gradient(135deg, #7e22ce, #a855f7); }
  .ai-team .ai-icon { background: linear-gradient(135deg, #4338ca, #6366f1); }
  .ai-card-title {
    font-size: 0.95em;
    font-weight: 700;
    color: #1a1a1a;
    line-height: 1.15;
  }
  .ai-card-sub {
    font-size: 0.68em;
    font-weight: 600;
    margin-top: 2px;
    letter-spacing: 0.02em;
  }
  .ai-ai .ai-card-sub   { color: #7e22ce; }
  .ai-team .ai-card-sub { color: #4338ca; }

  .ai-list {
    list-style: none;
    padding: 0;
    margin: 0;
    flex: 1 1 auto;
  }
  .ai-list li {
    position: relative;
    padding-left: 20px;
    margin-bottom: 6px;
    font-size: 0.8em;
    line-height: 1.3;
    color: #1a1a1a;
  }
  .ai-list li::before {
    content: '';
    position: absolute;
    left: 3px;
    top: 0.5em;
    width: 7px;
    height: 7px;
    border-radius: 50%;
  }
  .ai-ai .ai-list li::before   { background: #a855f7; }
  .ai-team .ai-list li::before { background: #6366f1; }

  .ai-footnote {
    margin-top: 8px;
    padding-top: 7px;
    border-top: 1px dashed #d8b4fe;
    font-size: 0.66em;
    font-style: italic;
    color: #7e22ce;
    text-align: center;
  }

  .ai-mid {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 0 4px;
  }
  .ai-mid-line {
    width: 0;
    flex: 1 1 auto;
    min-height: 24px;
    border-left: 2px dashed #c7d2fe;
  }
  .ai-mid-badge {
    width: 62px;
    padding: 7px 4px;
    border-radius: 10px;
    background: linear-gradient(135deg, #4338ca, #7e22ce);
    color: #ffffff;
    font-size: 0.48em;
    font-weight: 700;
    line-height: 1.15;
    text-align: center;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    box-shadow: 0 3px 10px rgba(67, 56, 202, 0.3);
  }

  .ai-conclusion {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 18px;
    border-radius: 12px;
    background: linear-gradient(135deg, #4338ca 0%, #7e22ce 100%);
    color: #ffffff;
    font-size: 0.8em;
    line-height: 1.4;
    box-shadow: 0 4px 14px rgba(67, 56, 202, 0.25);
  }
  .ai-conclusion strong { color: #fde68a; }
  .ai-check {
    flex-shrink: 0;
    width: 32px;
    height: 32px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.2);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.05em;
    font-weight: 700;
    color: #ffffff;
  }
---

<!-- _class: lead -->

# Сервис автоматической псевдонимизации ПДн

## Безопасная передача документов без риска утечки

**Команда 13**

---

## 01. БИЗНЕС-КОНТЕКСТ

### Документ можно передавать без страха утечки

<div class="columns">
<div>

**Проблема:**
- Ручной поиск ПДн — медленно
- Риск утечки при передаче
- Штрафы регуляторов

</div>
<div>

**Решение:**
- Автодетекция 21 типа ПДн
- Замена ПДн на токены: `[LAST_NAME_1]`, `[PHONE_1]`

</div>
</div>

<div class="demo">
  <div class="demo-card demo-before">
    <div class="demo-label">Было · ПДн в открытом виде</div>
    <p>Охрана требует указывать паспорт <span class="pii">45хх12хх123456</span>, иначе не пустят.</p>
  </div>
  <div class="demo-arrow">→</div>
  <div class="demo-card demo-after">
    <div class="demo-label">Стало · ПДн заменены токеном</div>
    <p>Охрана требует указывать паспорт <span class="token">[PASSPORT_1]</span>, иначе не пустят.</p>
  </div>
</div>

**Цель:** снизить риски передачи персональных данных в сторонние сервисы

---

## 02. ЧТО ДЕЛАЕТ СИСТЕМА

### Текст → детекция ПДн → токенизация

<div class="columns">
<div>

**ВХОД:**
- `text` — до 50 000 символов (обязательное)
- `mode` — режим: `mask` / `tag` / `anonymize` (опц., по умолчанию `mask`)

</div>
<div>

**ВЫХОД:**
- `pseudonymized_text` — текст с токенами
- `entities_found` — `{type, text, start, end, confidence}`
- `needs_human_review` — флаг ручной проверки
- `token_map` — `token → значение` (только `anonymize`)
- `model_version`, `request_id`

</div>
</div>

**Режимы и формат токенов:**
- `mask` → `[TYPE_N]` (например `[LAST_NAME_1]`)
- `tag` → `<TYPE_N>`
- `anonymize` → `[[TYPE_N]]` + `token_map`

---

## 03. ДАННЫЕ

### Два открытых датасета от red_mad_robot R&D

<div class="columns">
<div>

**`pii_train`**
- 17,137 строк
- 21 тип ПДн, формат BIO
- Синтетика + реальные логи
- Сложные кейсы, опечатки

</div>
<div>

**`pii_benchmark`**
- 2,841 строка
- Отложенный тест (held-out)
- Лицензия MIT
- Не пересекается с train

</div>
</div>

**21 тип ПДн** — четыре семейства сущностей:

<div class="pii-table">
  <div class="pii-col person">
    <div class="pii-head">ФИО · Person <span class="count">3</span></div>
    <div class="pii-body">
      <code>FIRST_NAME</code>
      <code>LAST_NAME</code>
      <code>MIDDLE_NAME</code>
    </div>
  </div>
  <div class="pii-col location">
    <div class="pii-head">Адрес · Location <span class="count">6</span></div>
    <div class="pii-body">
      <code>COUNTRY</code>
      <code>REGION</code>
      <code>DISTRICT</code>
      <code>CITY</code>
      <code>STREET</code>
      <code>HOUSE</code>
    </div>
  </div>
  <div class="pii-col contacts">
    <div class="pii-head">Контакты · Contacts <span class="count">4</span></div>
    <div class="pii-body">
      <code>EMAIL</code>
      <code>PHONE</code>
      <code>URL</code>
      <code>IP_ADDRESS</code>
    </div>
  </div>
  <div class="pii-col documents">
    <div class="pii-head">Документы · Documents <span class="count">8</span></div>
    <div class="pii-body">
      <code>PASSPORT</code>
      <code>INN</code>
      <code>SNILS</code>
      <code>OMS</code>
      <code>CREDIT_CARD</code>
      <code>DRIVER_LICENSE</code>
      <code>MILITARY_ID</code>
      <code>BIRTH_CERTIFICATE</code>
    </div>
  </div>
</div>

---

## 04. АРХИТЕКТУРА

### Схема сервиса

<div class="arch">

  <div class="arch-node arch-user">Пользователь</div>

  <div class="arch-link">
    <span class="arch-chip req">↓ POST /v1/anonymize</span>
    <span class="arch-chip res">↑ pseudonymized_text, entities_found</span>
  </div>

  <div class="arch-node arch-api">API Gateway / Backend</div>

  <div class="arch-link">
    <span class="arch-chip req">↓ запрос</span>
    <span class="arch-chip res">↑ успешный ответ</span>
  </div>

  <div class="arch-service">
    <div class="arch-service-title">Сервис автоматической псевдонимизации</div>
    <div class="arch-flow">
      <div class="arch-step">
        <strong>Preprocessing</strong>
        <small>валидация · нормализация · чанкинг</small>
      </div>
      <div class="arch-arrow">→</div>
      <div class="arch-step model">
        <strong>NER Модель</strong>
        <small>rubert-tiny2 · чанки 512, перекрытие 64</small>
      </div>
      <div class="arch-arrow">→</div>
      <div class="arch-step">
        <strong>Postprocessing</strong>
        <small>склейка · замена на токены</small>
      </div>
    </div>
  </div>

  <div class="arch-connectors">
    <div class="arch-conn up">
      <div class="dash"></div>
      <span>model_artifact</span>
    </div>
    <div class="arch-conn down">
      <div class="dash"></div>
      <span>Latency, метрики уверенности</span>
    </div>
  </div>

  <div class="arch-cards">
    <div class="arch-card">
      <div class="arch-card-title">ML Lifecycle</div>
      <div class="arch-ml-flow">
        <div class="arch-mini">train / test data</div>
        <div class="arch-arrow">→</div>
        <div class="arch-mini">Обучение и оценка</div>
        <div class="arch-arrow">→</div>
        <div class="arch-mini store">MLflow runs</div>
      </div>
    </div>
    <div class="arch-card">
      <div class="arch-card-title">Логи / Мониторинг</div>
      <div class="arch-mon">
        <div class="arch-mini store">Логи</div>
        <div class="arch-caption">latency · confidence · 5xx · p95 / p99</div>
      </div>
    </div>
  </div>

</div>

<div class="arch-note">
  Online-обработка: один документ на запрос · модель встроена в процесс API · порт <code>8081</code> ·
  служебные <code>/health</code> и <code>/ready</code> · при <code>confidence &lt; 0.70</code> → <code>needs_human_review</code>
</div>

---

## 05. КОМПОНЕНТЫ

### Путь запроса от API до токенизации

<div class="columns">
<div>

**Компоненты:**
1. **FastAPI API** — валидация, `request_id`, `/health` и `/ready`
2. **Preprocessing** — нормализация, чанкинг (≤512 токенов, перекрытие 64)
3. **NER-модель** — детекция ПДн по чанкам
4. **Postprocessing** — склейка сущностей, глобальные смещения
5. **Токенизация / token_map** — замена на токены в рамках запроса (`token_map` живёт только внутри одного вызова)
6. **Мониторинг** — latency, уверенность

</div>
<div>

**Узкие места:**

| Проблема | Митигация |
|----------|-----------|
| Модель не загрузилась | 503, `/ready`, rollback |
| token_map не персистится | in-memory в рамках запроса, `TOKEN_MAP_TTL_SECONDS` — задел на будущее |
| Drift данных | Переоценка, дообучение |

</div>
</div>

---

<!-- _class: compact -->

## 06. КОНТРАКТ

### REST API с Pydantic-валидацией, `POST /v1/anonymize`

<div class="columns">
<div>

**Запрос**

```json
{
  "text": "Иванов Иван, тел. +7 999 111-11-11",
  "mode": "mask"
}
```

- `text` — обязательное, до 50 000 символов
- `mode` — опционально, по умолчанию `mask`:
  `mask`, `tag`, `anonymize`

</div>
<div>

**Ответ — 200 OK**

```json
{
  "pseudonymized_text": "[LAST_NAME_1] [FIRST_NAME_1], тел. [PHONE_1]",
  "entities_found": [
    {"type": "LAST_NAME", "text": "Иванов", "start": 0, "end": 6, "confidence": 0.99},
    {"type": "FIRST_NAME", "text": "Иван", "start": 7, "end": 11, "confidence": 0.99},
    {"type": "PHONE", "text": "+7 999 111-11-11", "start": 19, "end": 36, "confidence": 0.97}
  ],
  "needs_human_review": false,
  "token_map": null,
  "model_version": "v1.0.0-rubert-tiny2-ner-v1",
  "request_id": "3f2c1a9e-..."
}
```

</div>
</div>

**Формат токенов по режимам:** 

`mask` → `[TYPE_N]`
`tag` → `<TYPE_N>`
`anonymize` → `[[TYPE_N]]` + `token_map`

**SLA:** p95 ≤ 500 мс, p99 ≤ 1500 мс, 5xx < 1% 

**Ошибки:** `422 VALIDATION_ERROR`, `503 SERVICE_UNAVAILABLE`, `500 INTERNAL_ERROR`

---

## 07. ЭКСПЕРИМЕНТЫ

### Лёгкая модель для скорости vs base-размер для качества

<div class="columns">
<div>

**`cointegrated/rubert-tiny2`**

- **＋** быстрое обучение и инференс, мало памяти
- **＋** годится как baseline и fallback
- **－** мала ёмкость для 21 типа
- **－** хуже на редких типах и адресах

| Метрика | Значение |
|---------|----------|
| Precision | 0.758 |
| Recall | 0.724 |
| Micro F1 | **0.740** |
| Скорость | 1.0× |

</div>
<div>

**`rubert-base`**

- **＋** лучше качество на большинстве типов
- **＋** устойчивее к контексту и составным сущностям
- **－** медленнее в 5–6 раз
- **－** дороже в эксплуатации

| Метрика | Значение |
|---------|----------|
| Precision | 0.846 |
| Recall | 0.827 |
| Micro F1 | **0.836** |
| Скорость | ~5–6× медленнее |

</div>
</div>

**Вывод:** `rubert-base` даёт прирост качества, но проигрывает по скорости; в учебной реализации используется `rubert-tiny2` (CPU-инференс)

---

## 07. ЭКСПЕРИМЕНТЫ. РЕЗУЛЬТАТЫ ПО СУЩНОСТЯМ

### F1 по типам сущностей — exact matching, 21 тип

<div class="cols-3">
<div>

| Сущность | F1 |
|----------|----|
| EMAIL | <span class="f1-high">95.8</span> |
| HOUSE | <span class="f1-high">90.4</span> |
| MIDDLE_NAME | <span class="f1-high">89.4</span> |
| OMS | 87.8 |
| FIRST_NAME | 87.6 |
| URL | 87.3 |
| CREDIT_CARD | 85.4 |

</div>
<div>

| Сущность | F1 |
|----------|----|
| STREET | 85.1 |
| PHONE | 84.6 |
| COUNTRY | 83.9 |
| LAST_NAME | 82.3 |
| BIRTH_CERTIF. | 81.3 |
| CITY | 80.2 |
| DRIVER_LICENSE | 79.3 |

</div>
<div>

| Сущность | F1 |
|----------|----|
| PASSPORT | 79.0 |
| REGION | 78.1 |
| SNILS | 76.1 |
| MILITARY_ID | 76.0 |
| DISTRICT | 75.9 |
| INN | 65.8 |
| IP_ADDRESS | <span class="f1-low">33.5</span> |

</div>
</div>

**Проблемные:** IP_ADDRESS, INN, SNILS, DISTRICT — нужны regex-правила и проверка границ

---

## 08. АНАЛИЗ ОШИБОК

### Где модель ошибается

<div class="columns">
<div>

**Основные проблемы:**

1. **IP_ADDRESS (F1 = 33.5)**  
   Модель разбивает IP по точкам  
   *Решение:* regex-правило

2. **INN, SNILS (F1 = 65-76)**  
   Нужны пост-правила, проверка контрольных сумм  
   *Решение:* NER + валидация формата

3. **Адресные сущности**  
   CITY, DISTRICT, STREET смешиваются  
   *Решение:* проверка границ

</div>
<div>

**Риски:**

- **Переобучение** — модель запоминает шаблоны
- **Domain shift** — хуже на реальных документах
- **Шум разметки** — часть меток LLM-ассистированная
- **Дисбаланс классов** — редкие типы представлены меньше
- **False negative** — пропуск ПДн критичнее

**Митигация:** гибридная архитектура, аудит, переоценка

</div>
</div>

---

<!-- _class: compact -->

## 09. ТЕСТИРОВАНИЕ

### Unit, integration, edge cases, UAT

<div class="columns">
<div>

**Тест-план**

- **Unit** — нормализация пробелов и пустого текста; чанкинг: пустой/короткий текст, перекрытие, полное покрытие 50 000 символов; токенизация в режимах `mask` и `tag`; валидация длины: 50 000 принимается, 50 001 → `422 VALIDATION_ERROR`
- **Model** — инициализация пайплайна; `predict_chunks`: пустые чанки, глобальные смещения, склейка сущности на границе чанков, ПДн в конце 50 000 символов
- **Integration** — `POST /v1/anonymize` через `TestClient`: длинный документ, маскирование EMAIL, превышение лимита → `422`; реальные типы сущностей (`FIRST_NAME`, `PASSPORT`)
- **Edge cases** — пустой список чанков/сущностей; разрыв и склейка сущности на границе чанков; ПДн в конце документа; граница лимита 50 000 / 50 001
- **UAT** — приёмка бизнес-заказчиком на размеченном наборе

</div>
<div>

**Найденный баг**

Без поля `text` сервис отдавал `500` вместо `422`.

**Исправление:** явная проверка обязательных полей в Pydantic + единый конверт ошибок, обновлён `api_contract.md`.

</div>
</div>

---

## 10. ДЕПЛОЙ

### Docker + CI/CD — воспроизводимость и readiness-пробы

<div class="columns">
<div>

**Локальный запуск**

```bash
uvicorn src.pseudonymizer.api.app:app --reload --port 8081
```

**Контейнер**

```bash
docker build -f docker/Dockerfile -t pseudonymizer .
docker run --rm -p 8081:8081 pseudonymizer
```

**Через compose**

```bash
docker compose up --build
```

</div>
<div>

**CI/CD (учебный уровень)**
- Линтеры + pytest при каждом push
- Сборка Docker-образа

**Production-маршрут**
- Kubernetes, readiness/liveness (`/health`, `/ready`)
- Rollback по checksum артефакта
- Canary / blue-green

</div>
</div>

**Ограничение:** реальный облачный деплой в учебном проекте не выполнялся

---

## 11. МОНИТОРИНГ

### Технические и модельные метрики

<div class="columns">
<div>

**Метрики:**
- **Технические:** запросы/час, 5xx, p95 latency (≤ 500 мс), p99 (≤ 1500 мс)
- **Модельные:** доля ручных правок, средняя уверенность, переоценка на benchmark (F1, Recall, Precision)

**Алерты:**
- 5xx > 1% за 10 мин → разработчику
- p95 > 500 мс за 15 мин → проверка нагрузки
- Recall ниже порога → дообучение

</div>
<div>

**Действия при отклонениях:**

1. **Деградация модели:**  
   Откат на предыдущую версию (checksum, readiness)

2. **Drift данных:**  
   Пополнение train, дообучение

3. **Приватность:**  
   Минимизация хранения, строгая авторизация, запрет ПДн в логах, аудит доступа

</div>
</div>

---

## 12. ИИ-АССИСТЕНТ В РАБОТЕ

### ИИ ускоряет рутину — команда отвечает за результат

<div class="ai-flow">
  <div class="ai-flow-node">Идея / требования</div>
  <div class="ai-flow-arrow">→</div>
  <div class="ai-flow-node ai-flow-ai">ИИ: каркас, код, тесты, доки</div>
  <div class="ai-flow-arrow">→</div>
  <div class="ai-flow-node ai-flow-human">Команда: review, аудит, приёмка</div>
  <div class="ai-flow-arrow">→</div>
  <div class="ai-flow-node ai-flow-done">Готовый сервис</div>
</div>

<div class="ai-grid">
  <div class="ai-card ai-ai">
    <div class="ai-card-head">
      <div class="ai-icon">🤖</div>
      <div>
        <div class="ai-card-title">Зона ИИ-ассистента</div>
        <div class="ai-card-sub">Ускорение рутины</div>
      </div>
    </div>
    <ul class="ai-list">
      <li>Формирование каркаса репозитория</li>
      <li>Написание рутинного кода</li>
      <li>Генерация автотестов</li>
      <li>Черновики технической документации</li>
    </ul>
    <div class="ai-footnote">на основе наших спецификаций</div>
  </div>

  <div class="ai-mid">
    <div class="ai-mid-line"></div>
    <div class="ai-mid-badge">Human<br>review</div>
    <div class="ai-mid-line"></div>
  </div>

  <div class="ai-card ai-team">
    <div class="ai-card-head">
      <div class="ai-icon">👥</div>
      <div>
        <div class="ai-card-title">Зона команды</div>
        <div class="ai-card-sub">Решения и ответственность</div>
      </div>
    </div>
    <ul class="ai-list">
      <li>Бизнес-требования и правила</li>
      <li>Выбор ML-модели, тюнинг гиперпараметров</li>
      <li>Аудит безопасности</li>
      <li>Настройка деплоя</li>
      <li>Приёмка результата и защита проекта</li>
    </ul>
  </div>
</div>

<div class="ai-conclusion">
  <span class="ai-check">✓</span>
  ИИ помог быстрее пройти путь от идеи до кода, но <strong>именно команда несёт ответственность</strong> за качество, безопасность данных и готовность сервиса к использованию
</div>

---

## 13. ВЫВОДЫ

### Итоговое решение — гибридная архитектура

<div class="columns">
<div>

**Результаты экспериментов**
- Base BERT: Micro F1 **0.740 → 0.836**
- Цена прироста — latency в 5–6 раз выше
- Rubert-iny2 — baseline или fallback

**Основные ошибки**
- IP_ADDRESS, INN, SNILS, DISTRICT, MILITARY_ID
- Адресные сущности чувствительны к границам

</div>
<div>

**Целевая схема**

```
NER + regex/правила
    + пороги уверенности
    + аудит false negative
```

**Критерии выбора:** не только F1, но и latency, стоимость инференса, полнота обнаружения ПДн, риск утечки

</div>
</div>

---

<!-- _class: compact -->

## 14. ИТОГ

### Ограничения и следующий шаг

<div class="columns">
<div>

**Ограничения**
- Оценка на синтетике и открытом бенчмарке. Реальных обезличенных <i>документов</i> в тесте нет, метрики на проде могут быть ниже
- Дисбаланс классов
- Лимит API — 50 000 символов; чанкинг 512 токенов, перекрытие 64 — возможны артефакты склейки на стыках
- `token_map` живёт в рамках одного запроса; `TOKEN_MAP_TTL_SECONDS` объявлен, но не используется (задел на следующий шаг 7)
- Сервис однопользовательский, разделение пользователей не реализовано

**Риски:** на реальных документах модель может пропустить ПДн и документ уйдёт на аутсорс необезличенным; на границах чанков возможны артефакты склейки сущностей
</div>
<div>

**Следующий шаг**
1. Автопереобучение по расписанию (MLflow)
2. Тестирование порогов уверенности модели
3. Новый эндпоинт `/v1/deanonymize` — реализация депсевдонимизации
4. Подвыборка, проверенная человеком
5. Активное обучение - дообучаем модель на примерах, где она ошибается, а не на случайных: быстрее чиним слабые типы (`IP_ADDRESS`, `INN`, `SNILS`)
6. Приём документов с OCR - возможность принимать сканы, PDF и DOCX
7. Многопользовательские механизмы (в т.ч. авторизация, хранение с TTL)

</div>
</div>

---

<!-- _class: lead -->

# Спасибо!

## Готовы к вопросам

**Сервис автоматической псевдонимизации ПДн**

Команда 13