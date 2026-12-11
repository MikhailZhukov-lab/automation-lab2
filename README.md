# Лабораторна робота № 8, варіант 1

Жуков Михайло Володимирович. Page Object Model, фікстури та тестові дані.

Рефакторинг власних 9 тестів ЛР6 та 17 тестів ЛР7. Додано 8 тестів деталей товару, 2 сценарії оформлення і перевірку доступу гостя. Разом 37 сценаріїв та один setup.

## Запуск

```powershell
cd D:\TEST8
npm ci
npx playwright install chromium
npm run typecheck
npm test
npm run test:stress
npm run report
```

Збереження окремих журналів і JSON:

```powershell
node scripts/run.cjs baseline
node scripts/run.cjs single
node scripts/run.cjs stress
python scripts/audit.py
node scripts/data-check.cjs
```

`baseline/` містить незмінені копії початкових тестів. Основний запуск використовує тільки `tests/`. Проєкти `chromium` і `internet` мають різні baseURL; `setup` готує сесію тільки для магазину. Кожен тест отримує окремий браузерний контекст. Повторний прогін виконує 37 × 5 + 1 = 186 перевірок; 4 workers означає кількість паралельних процесів, а не множник повторів.

`tests/pages/` і `tests/components/` містять локатори та дії, `tests/fixtures/` - композицію об'єктів, `tests/data/` - фабрику Faker та перелік товарів. `artifacts/` містить фактичні результати, вимірювання і скриншоти. У `.gitignore` виключено стан `.auth/` та тимчасові файли.

Генерація звіту після прогонів:

```powershell
python -m pip install -r requirements-report.txt
node scripts/capture.cjs
python scripts/build_report.py
python scripts/render_report.py
python scripts/verify_report.py
```

Для рендерингу потрібен Microsoft Word у Windows. Скрипти створюють звіти DOCX, Markdown і PDF у корені проєкту після запуску тестів. Готові документи до цього коміту не включено.

## Результати перевірки

- Початковий набір: 26 успішних перевірок.
- Після рефакторингу: 38 успішних перевірок разом із setup.
- Паралельний прогін: 186 успішних перевірок за приблизно 127 секунд, без падінь і пропусків.
- TypeScript: перевірку типів пройдено.

Репозиторій: https://github.com/MikhailZhukov-lab/automation-lab2/tree/8
