from pathlib import Path
import json, platform, subprocess
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
def read(p): return (ROOT/p).read_text(encoding='utf-8')
def data(p): return json.loads(read(p))
single=data('artifacts/single-results.json'); stress=data('artifacts/stress-results.json'); baseline=data('artifacts/baseline-results.json')
audit=data('artifacts/audit.json'); generated=data('artifacts/data-check.json')
doc=Document(); md=[]; counts={'Таблиця':0,'Лістинг':0,'Рисунок':0}
doc.core_properties.author='Жуков Михайло Володимирович'
doc.core_properties.title='Лабораторна робота № 8. Варіант № 1'
doc.core_properties.subject='Page Object Model, фікстури та тестові дані'
doc.core_properties.language='uk-UA'
sec=doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7)
sec.left_margin=Cm(2.5); sec.right_margin=sec.top_margin=sec.bottom_margin=Cm(1.5)
for name in ['Normal','Heading 1','Heading 2']:
    st=doc.styles[name]; st.font.name='Times New Roman'; st.font.size=Pt(14); st.font.color.rgb=RGBColor(0,0,0)
    st.font.bold=name!='Normal'; st.font.italic=False
    f=st.paragraph_format; f.space_before=f.space_after=Pt(0); f.line_spacing=1.5
    f.first_line_indent=Cm(0 if name=='Heading 1' else 1.25)
    f.alignment=A.JUSTIFY if name=='Normal' else A.LEFT
    f.page_break_before=False
    lang=OxmlElement('w:lang'); lang.set(qn('w:val'),'uk-UA'); st.element.get_or_add_rPr().append(lang)
def p(text='',align=None,bold=False):
    paragraph=doc.add_paragraph(); run=paragraph.add_run(text); run.bold=bold
    if align is not None: paragraph.alignment=align; paragraph.paragraph_format.first_line_indent=Cm(0)
    md.append(text+'\n'); return paragraph
def h(text,level=1,center=False):
    paragraph=doc.add_paragraph(text,style=f'Heading {level}')
    if center: paragraph.alignment=A.CENTER
    md.append('#'*(level+1)+' '+text+'\n'); return paragraph
def caption(kind,title):
    counts[kind]+=1; paragraph=p(f'{kind} {counts[kind]} - {title}',A.CENTER)
    paragraph.paragraph_format.space_before=Pt(6 if kind=='Таблиця' else 0)
    paragraph.paragraph_format.space_after=Pt(8 if kind=='Рисунок' else 6 if kind=='Лістинг' else 0)
def table(headers,rows,title,widths=None):
    t=doc.add_table(rows=1,cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    widths=widths or [17/len(headers)]*len(headers)
    for col,w in zip(t.columns,widths): col.width=Cm(w)
    for idx,values in enumerate([headers]+rows):
        cells=t.rows[0].cells if idx==0 else t.add_row().cells
        trPr=t.rows[idx]._tr.get_or_add_trPr(); prevent=OxmlElement('w:cantSplit'); trPr.append(prevent)
        if idx==0: trPr.append(OxmlElement('w:tblHeader'))
        for cell,value,w in zip(cells,values,widths):
            cell.width=Cm(w); cell.text=str(value)
            for paragraph in cell.paragraphs:
                f=paragraph.paragraph_format; f.first_line_indent=Cm(0); f.line_spacing=1; f.space_before=f.space_after=Pt(0)
                paragraph.alignment=A.CENTER if idx==0 else A.LEFT
                if idx==0 or len(rows)<=6: f.keep_with_next=True
                for run in paragraph.runs: run.font.name='Times New Roman'; run.font.size=Pt(10 if len(headers)>=6 else 12); run.bold=idx==0
            if idx==0:
                shade=OxmlElement('w:shd'); shade.set(qn('w:fill'),'D9E2F3'); cell._tc.get_or_add_tcPr().append(shade)
    borders=OxmlElement('w:tblBorders')
    for side in ['top','left','bottom','right','insideH','insideV']:
        edge=OxmlElement('w:'+side); edge.set(qn('w:val'),'single'); edge.set(qn('w:sz'),'4'); edge.set(qn('w:color'),'000000'); borders.append(edge)
    t._tbl.tblPr.append(borders)
    md.append('| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+ '\n'.join('| '+' | '.join(str(x).replace('\n','; ') for x in r)+' |' for r in rows)+'\n')
    caption('Таблиця',title)
def listing(code,title):
    for line in code.strip('\n').splitlines():
        paragraph=doc.add_paragraph(); f=paragraph.paragraph_format
        f.first_line_indent=Cm(0); f.line_spacing=1; f.keep_with_next=True; paragraph.alignment=A.LEFT
        run=paragraph.add_run(line); run.font.name='Consolas'; run.font.size=Pt(9)
    md.append('```\n'+code.strip()+'\n```\n'); caption('Лістинг',title)
def fragment(path,start,end,title): listing('\n'.join(read(path).splitlines()[start-1:end]),title+' ('+path+')')
def figure(path,title):
    paragraph=doc.add_paragraph(); paragraph.alignment=A.CENTER; paragraph.paragraph_format.first_line_indent=Cm(0)
    paragraph.paragraph_format.keep_with_next=True
    paragraph.add_run().add_picture(str(ROOT/path),width=Cm(16.5))
    md.append(f'![{title}]({path})\n'); caption('Рисунок',title)
def summary(result):
    s=result['stats']; return f"{s['expected']} пройдено, {s['unexpected']} не пройдено, {s['skipped']} пропущено; {s['duration']/1000:.2f} с"

for line in ['Державний вищий навчальний заклад','Ужгородський національний університет','Факультет інформаційних технологій']: p(line,A.CENTER,True)
for _ in range(6): p('',A.CENTER)
p('Лабораторна робота № 8',A.CENTER,True)
title=p('',A.CENTER); title.add_run('Тема: ').bold=True; title.add_run('«Page Object Model, фікстури та тестові дані»')
md.append('Тема: «Page Object Model, фікстури та тестові дані»\n')
p('Варіант № 1',A.CENTER)
for _ in range(7): p('',A.CENTER)
for line in ['Виконав студент IV курсу','Спеціальності «Інженерія','програмного забезпечення»','Жуков Михайло Володимирович']: p(line,A.RIGHT)
for _ in range(4): p('',A.CENTER)
p('Ужгород-2026',A.CENTER,True); doc.add_page_break()
h('1. Мета, завдання та інструменти')
p('Я переробив власні тести лабораторних робіт № 6 і № 7 за патерном Page Object Model. Мета роботи - відокремити дії зі сторінкою від перевірок, передавати об’єкти через фікстури, повторно використовувати стан входу та отримувати відтворювані дані покупця.')
p('Для варіанта № 1 я створив сторінку деталей товару і компонент ProductDetails з назвою, ціною, описом та кнопками. Перевірив відповідність картки й деталей для шести товарів, а також додавання й видалення з деталей. Повний код подаю окремо в папці tests; у звіті залишив потрібні фрагменти.')
p('Початкові файли взято з D:\\TEST6\\lab6_playwright\\tests і D:\\TEST7\\tests. Їхні незмінені копії зберіг у baseline. Джерельні папки не редагував. Нижче навів фактичне середовище запуску.')
lock=data('package-lock.json')['packages']; browser=data('artifacts/browser.json')['version']
table(['Інструмент','Версія / призначення'],[['ОС',platform.platform()],['Node.js',subprocess.check_output(['node','--version'],text=True).strip()],['TypeScript',lock['node_modules/typescript']['version']],['Playwright',lock['node_modules/@playwright/test']['version']],['Faker',lock['node_modules/@faker-js/faker']['version']],['Chromium',browser],['Стенди','saucedemo.com; the-internet.herokuapp.com']], 'Середовище виконання',[4,13])
h('2. Сторінкові об’єкти, компоненти та фікстури')
p('Сторінковий об’єкт зберігає локатори й описує дії користувача. Наприклад, loginAs заповнює два поля та надсилає форму. Перевірку успішного входу я залишив у тесті. Це дає змогу викликати ту саму дію для правильного пароля, порожньої форми й заблокованого користувача.')
p('Компонент отримує кореневий Locator і шукає елементи всередині нього. Так кнопка додавання належить конкретному товару. Для деталей використав корінь #inventory_item_container, а для каталогу - окрему картку. Основні рішення зібрав у таблиці.')
table(['Механізм','Як використав'],[['Page Object','LoginPage, InventoryPage, CartPage, CheckoutPage, ProductDetailsPage та сторінки ЛР7'],['Компонент','Header, ProductCard, ProductDetails і DataTable приймають кореневий Locator'],['Фікстура','Створює об’єкт для конкретного тесту; inventoryPage також відкриває каталог'],['storageState','Setup зберігає .auth/standard.json; новий контекст завантажує копію стану'],['Faker seed','Автоматична фікстура обчислює seed з повного шляху назви тесту']], 'Поділ відповідальності',[4,13])
h('3. Специфікація та граничні випадки')
p('Я зберіг усі 26 сценаріїв попередніх робіт: 9 для магазину та 17 для The Internet. Додав 11 сценаріїв: 8 для деталей товару, 2 для оформлення й 1 для заборони доступу гостя. Проєкт setup виконує ще одну підготовчу перевірку входу.')
p('Стенд магазину має шість товарів. Очікувану ціну й опис я читаю з картки, а потім порівнюю з деталями. Перед переходом перевіряю назву, формат ціни та непорожній опис, щоб порівняння порожніх значень не дало хибного успіху. Граничні сценарії подано нижче.')
table(['Вхід / умова','Очікувана поведінка'],[['standard_user / secret_sauce','Відкриття каталогу та заголовок Products'],['locked_out_user','Повідомлення про блокування; адреса не є каталогом'],['Порожня форма входу','Username is required'],['Гість відкриває /inventory.html','Відмова в доступі'],['Порожнє lastName покупця','Last Name is required'],['Додавання і видалення одного товару','Лічильник 1, потім його відсутність']], 'Позитивні й негативні умови',[7,10])
h('4. Вимірювання до і після рефакторингу')
p('Команди з методички шукають конкретний текст у файлах *.spec.ts. У моїй роботі № 6 тести написані на JavaScript, а Username міститься у helpers.js. Тому буквальний пошук лише у тестових файлах дає 0. Для чесного порівняння я окремо порахував усі вихідні файли та фактичний data-test локатор картки.')
table(['Показник','До','Після'],[['Username тільки у файлах сценаріїв','0','0'],['Username у всьому робочому коді','1 (helpers.js)','1 (LoginPage)'],["Буквальний locator('.inventory_item')",'0','1'],['Картка каталогу з урахуванням data-test','3','1'],['Визначення локаторів у нових *.spec.ts','Були в обох наборах','0'],['expect у сторінках і компонентах','Не застосовувалось','0']], 'Кількість місць для редагування',[10,3.5,3.5])
p('Поле Username вже було централізоване, тому зменшення 1 до 1 я не називаю скороченням дублювання. Реальний виграш для картки каталогу - три місця замінено одним. Скрипт scripts/audit.py повторює підрахунок і записує SHA-256 початкових файлів у artifacts/audit.json.')
h('5. Структура програми та ключові рішення')
p('Я розмістив основні модулі за їхньою роллю. Таблиця показує, де шукати конкретну дію й які методи є частиною об’єкта.')
table(['Модуль / об’єкт','Що робить; основні методи'],[['pages/login.page.ts','LoginPage: open, loginAs'],['pages/inventory.page.ts','InventoryPage: open, product, sortBy, prices'],['pages/cart.page.ts; checkout.page.ts','CartPage: checkout; CheckoutPage: fillCustomer, finish'],['pages/product-details.page.ts','ProductDetailsPage: backToProducts; компоненти header і details'],['components/product-card.component.ts','ProductCard: addToCart, remove, openDetails'],['components/product-details.component.ts','ProductDetails: addToCart, remove'],['components/header.component.ts','Header: openCart; публічний cartBadge'],['pages/internet.page.ts','Dropdown, Checkboxes, Slider, Alerts, Dynamic, Upload, Download, AddRemove, Windows, NewWindow, Editor'],['pages/tables.page.ts; components/data-table.component.ts','TablesPage: open; DataTable: row, cell, sortByLastName, totalCents'],['fixtures/index.ts; fixtures/internet.ts','Типізовані об’єкти та автоматична seedFaker'],['data/factories.ts','Customer, makeCustomer, hash']], 'Модулі в папці tests',[7,10])
p('Фікстура inventoryPage відкриває каталог перед передаванням об’єкта тесту. Інші об’єкти магазину не змінюють сторінку під час створення, тому не порушують порядок дій сценарію.')
fragment('tests/fixtures/index.ts',11,20,'Створення сторінкових об’єктів')
p('Автоматична фікстура встановлює seed перед кожним тестом. Значення записується в анотації звіту. Воно не залежить від номера worker чи повтору, тому повторний запуск тесту отримує ті самі дані.')
fragment('tests/fixtures/index.ts',21,27,'Фіксація генератора для кожного тесту')
p('Фабрика повертає ім’я, прізвище та п’ятизначний індекс. overrides застосовується останнім, тому негативний тест може явно залишити прізвище порожнім.')
fragment('tests/data/factories.ts',1,10,'Фабрика покупця та обчислення seed')
p('Setup використовує ту саму фікстуру LoginPage. Після перевірки адреси він записує стан. У конфігурації залежність dependencies забезпечує запуск цієї підготовки перед тестами магазину.')
fragment('tests/auth.setup.ts',1,7,'Підготовка стану автентифікації')
p('Негативний сценарій оформлення залишив коротким: з його тіла видно товар, перехід до форми та поле, яке перевіряється. У тесті немає селекторів.')
fragment('tests/checkout.spec.ts',14,20,'Оформлення з порожнім прізвищем')
h('6. Контрольні сценарії з методички')
p('Я виконав чотири показові сценарії з методички. Фактичний статус узято з JSON одиночного прогону, а не з прикладу колеги.')
table(['Сценарій','Очікувано','Фактично','Статус'],[['Додавання товару','Лічильник 1','Лічильник 1','Пройдено'],['Сортування lohi','6 цін за зростанням','Порядок перевірено','Пройдено'],['Оформлення','Thank you for your order!','Текст збігся','Пройдено'],['Порожнє прізвище','Last Name is required','Помилку перевірено','Пройдено']], 'Показові перевірки',[4,5,5,3])
h('7. Результати тестування та ізоляція')
p('Для порівняння я запустив незмінені копії попередніх тестів. Далі виконав одиночний прогін нового набору та повторний прогін із чотирма workers. Повні журнали й JSON збережено в artifacts.')
p('Перший робочий запуск виявив помилку перенесення фільтра рядка Conway: внутрішній локатор повторно включав корінь таблиці й не знаходив комірку. Я виправив відносний пошук у DataTable.row та повторив перевірку. Початковий невдалий запуск зберіг в artifacts/development-first-results.json; таблиця нижче містить результати виправленої версії.')
table(['Набір','Результат'],[['Початкові тести',summary(baseline)],['Після рефакторингу',summary(single)],['workers=4, repeat-each=5',summary(stress)]], 'Підсумки фактичних запусків',[6,11])
p('Нижче кожен сценарій одиночного прогону має окремий рядок. Для компактності вхідні дані та очікування описані назвою сценарію; фактичний статус підтверджує виконання його тверджень.')
def flatten(suites):
    for suite in suites:
        yield from suite.get('specs',[])
        yield from flatten(suite.get('suites',[]))
rows=[]
def outcome(title):
    for marker,expected in [
        ('підготовка входу','Каталог; файл стану'),('подякою','Thank you for your order!'),
        ('прізвище','Last Name is required'),('шість товарів','6 карток'),
        ('lohi','6 цін за зростанням'),('hilo','6 цін за спаданням'),('Z до A','6 назв у порядку Z-A'),
        ('лічильник','Лічильник 1'),('очищає кошик','Лічильник відсутній'),
        ('коректні дані','Каталог, Products'),('заблокований','Помилка locked out'),
        ('порожня форма','Username is required'),('гість','Доступ заборонений'),
        ('деталі відповідають','Назва, ціна й опис збігаються'),('оновлює каталог','Лічильник 1; Remove в каталозі'),
        ('D1:','alert прийнято'),('D2:','You clicked: Cancel'),('D3:','You entered: Тестове значення'),
        ('L1:','Hello World!; loading сховано'),('U1:','upload-sample.txt'),('U2:','Файл збережено; розмір > 0'),
        ('F1:','Option 2; value=2'),('F2:','Перший увімкнений, другий вимкнений'),('F3:','Значення 1.5'),
        ('T1:','4 рядки'),('T2:','Conway; email; $50.00'),('T3:','Прізвища за зростанням'),('T4:','25100 центів'),
        ('V1:','Кількість від 0 до 5'),('V2:','Після видалення 4, потім 3'),
        ('W1:','Обидва заголовки; 1 вкладка після закриття'),('W2:','Уведений текст у фреймі')]:
        if marker in title: return expected
    raise ValueError(title)
for spec in flatten(single['suites']):
    for test in spec['tests']:
        passed=test['status']=='expected'
        title=spec['title']
        rows.append([str(len(rows)+1),test['projectName'],title,outcome(title), 'Відповідає' if passed else test['status'],'Пройдено' if passed else 'Не пройдено'])
table(['№','Група','Вхідні дані / сценарій','Очікувано','Фактично','Статус'],rows,'Повний перелік перевірок',[.7,1.7,6.4,3.1,2.5,2.6])
p('Підсумок одиночного прогону: '+summary(single)+'. Підсумок повторного прогону: '+summary(stress)+'. У конфігурації retries дорівнює 0: автоматичних повторних спроб після падіння немає.')
p('Команда --workers=4 --repeat-each=5 означає п’ять повторів кожного сценарію та максимум чотири паралельні процеси. Це 37 × 5 + 1 = 186 перевірок разом із setup, а не двадцять послідовних запусків усього набору. Кожен тест має свій браузерний контекст і копію початкового стану.')
h('8. Власні тестові дані')
p('Для окремої перевірки фабрики я використав seed, обчислений з рядка «Лабораторна 8 > власні дані». Скрипт scripts/data-check.cjs двічі встановив однаковий seed і викликав справжню makeCustomer. Обидва об’єкти збіглися; негативний об’єкт має порожнє прізвище.')
listing('\n'.join(f'{key}: {json.dumps(value,ensure_ascii=False)}' for key,value in generated.items()),'Фактичні дані фабрики (artifacts/data-check.json)')
p('Відтворюваність залежить також від версії Faker і порядку звернень до генератора. Я зберіг package-lock.json, тому npm ci встановлює ті самі версії. У сценарії оформлення JSON покупця додається як вкладення customer до HTML-звіту.')
h('9. Інтерфейс і запуск')
h('9.1. CLI',2)
p('Я запускаю команди з D:\\TEST8. Для перевірки типів використовую tsc, для тестів - Playwright. Наведені команди відтворюють перевірку коду, звичайний прогін і перевірку ізоляції.')
listing('npm ci\nnpx playwright install chromium\nnpm run typecheck\nnpm test\nnpx playwright test --workers=4 --repeat-each=5\nnpm run report','Команди запуску (PowerShell)')
p('Рисунок нижче показує кінець фактичного журналу повторного прогону. Це браузерне відображення збереженого CLI-виводу з artifacts/stress-run.txt, а не знімок вікна термінала.')
figure('artifacts/screenshots/cli-log.png','Збережений CLI-вивід повторного прогону')
h('9.2. Вебінтерфейс',2)
p('Власного GUI я не створював: тести керують браузером на навчальних стендах. На знімку каталогу видно шість карток, з яких сценарій читає назву, ціну та опис.')
figure('artifacts/screenshots/inventory.png','Каталог Swag Labs під standard_user')
p('Після натискання назви рюкзака відкривається сторінка деталей. Її компонент містить дані товару та кнопку Add to cart, а сторінковий об’єкт відповідає за повернення до каталогу.')
figure('artifacts/screenshots/details.png','Деталі Sauce Labs Backpack')
h('10. Індивідуальний варіант та перевірка рішення')
h('10.1. Деталі товару',2)
p('Для шести назв із tests/data/products.ts я створив окремі параметризовані тести. Якщо один товар має неправильний опис, звіт показує його назву, а інші перевірки продовжуються. Компонент ProductDetails відокремлений від ProductCard, бо на сторінці деталей інша розмітка та немає дії openDetails.')
fragment('tests/product-details.spec.ts',3,16,'Відповідність картки та деталей')
p('Два додаткові сценарії перевіряють стан кошика після роботи зі сторінкою деталей. Після повернення до каталогу я перевіряю також кнопку картки, щоб підтвердити узгодженість обох сторінок.')
fragment('tests/product-details.spec.ts',17,26,'Додавання зі сторінки деталей')
h('10.2. Рефакторинг лабораторної № 7',2)
p('Я переніс 17 сценаріїв The Internet у tests/internet. Об’єкти сторінок надаються окремими фікстурами. Для таблиці створив DataTable. Перевірки діалогів виконуються після завершення respond, тому твердження не губляться всередині обробника події.')
p('Проєкт internet має власний baseURL і порожній storageState. Йому не потрібна авторизація магазину. Збереження завантажених файлів через testInfo.outputPath забезпечує окремий шлях для кожного тесту та кожного повтору.')
h('10.3. Текст саморецензії',2)
p('Я перевірив локатори, твердження, фікстури й ізоляцію контекстів. Скрипт scripts/audit.py підтвердив відсутність визначень локаторів у сценаріях та expect в об’єктах. Компоненти відповідають змістовним блокам інтерфейсу; окремих класів для кожної кнопки немає.')
p('DRY застосував до локаторів, входу й фабрики покупця. DAMP зберіг у тестах оформлення: послідовність додавання товару, відкриття кошика та заповнення форми видно без переходу до допоміжного сценарію. Повторний паралельний прогін перевірив незалежність тестів у межах виконаних запусків.')
p('Це саморецензія; незалежну рецензію ще потрібно отримати. Робота збережена в D:\\TEST8. Публікацію на Git відкладено, тому посилання на репозиторій поки немає. Стан .auth/standard.json виключено через .gitignore.')
heading=h('Висновки',center=True); heading.paragraph_format.page_break_before=True
p('Я переніс 26 сценаріїв лабораторних № 6 і № 7 на сторінкові та компонентні об’єкти. Тести отримують ці об’єкти через фікстури, а визначення локаторів зосереджені в окремому шарі коду. Для картки каталогу кількість місць редагування зменшилася з трьох до одного.')
p('У варіанті № 1 я реалізував ProductDetailsPage і ProductDetails. Шість тестів перевіряють відповідність даних картки й деталей. Ще два сценарії перевіряють додавання та видалення товару з оновленням стану каталогу.')
p('Найбільше уваги потребували межі компонентів, очікування сортування та незалежність даних. Для елементів деталей я використав окремий контейнер, для змінюваного порядку - expect.poll, а для Faker - автоматичне встановлення seed перед кожним тестом.')
p('Фактичний повторний прогін дав результат: '+summary(stress)+'. Перевірка типів і аудит структури коду пройшли. Seed відтворює дані покупця; тестові контексти не передають кошик один одному.')
p('Рішення перевірене у Chromium на двох зовнішніх навчальних стендах. Я не проводив перевірку в усіх браузерах. Незалежна рецензія та публікація репозиторію залишаються окремими кроками після локальної підготовки роботи.')
h('Відповіді на контрольні запитання',center=True)
answers=[
('Що інкапсулює сторінковий об’єкт? Чому локатори в ньому приватні?','Він приховує розмітку й послідовність дій зі сторінкою. Приватні локатори не дають тесту обходити методи. Публічними я залишив елементи, стан яких перевіряється: помилки, назви, ціни та кнопки додавання й видалення.'),
('Чому конструктор компонента приймає кореневий локатор, а не сторінку?','Корінь обмежує пошук конкретним блоком. Наприклад, ProductCard знаходить Add to cart тільки у вибраній картці. Це дозволяє незалежно працювати з кількома однаковими компонентами.'),
('Чому в курсі прийнято не розміщувати твердження в сторінкових об’єктах?','Очікуваний результат визначає тест. Об’єкт описує дію, яку можна використати і в позитивному, і в негативному сценарії. Тому loginAs не перевіряє успішний вхід самостійно.'),
('Як працює збережений стан автентифікації? Навіщо проєкт setup і параметр dependencies?','storageState зберігає cookies і localStorage; sessionStorage автоматично не зберігається. Setup виконує вхід та записує файл, а dependencies визначає порядок підготовки. Нові контексти магазину отримують копії цього стану.'),
('Чому тести входу скидають збережений стан? Що станеться без цього?','Перевірка входу має починатися з гостя. Інакше попередня авторизація може приховати помилку або змінити поведінку сторінки. У login.spec.ts я явно задав порожні cookies та origins і додав тест доступу гостя.'),
('Чим фікстура відрізняється від гачка beforeEach?','Фікстура має ім’я, тип, залежності й етап очищення після use. Звичайна фікстура створюється на запит тесту. beforeEach запускає підготовку для кожного тесту відповідного блоку, але сам не передає типізований об’єкт через параметр тесту.'),
('Що означає параметр auto у фікстурі?','Автоматична фікстура виконується без явного запиту з тесту. Я використав auto: true для seedFaker, щоб жоден сценарій не пропустив встановлення seed.'),
('Навіщо фіксувати початкове значення генератора Faker? Чому для кожного тесту окремо?','Однаковий seed дає повторювану послідовність за тієї самої версії й порядку викликів. Повторне встановлення перед тестом усуває залежність від того, скільки значень згенерував попередній тест.'),
('У чому різниця між DRY і DAMP? Як вона проявилася у вашому рефакторингу?','DRY зменшує дублювання знань, DAMP підтримує зрозумілий опис сценарію. Локатори й фабрику я централізував, але зрозумілі кроки оформлення залишив у кожному тесті.'),
('Що показує запуск --workers=4 --repeat-each=5?','Він виконує кожен сценарій п’ять разів із максимум чотирма паралельними workers. Такий прогін допомагає виявити залежність від порядку й спільного стану. У моєму наборі це 185 виконань сценаріїв і одна підготовка входу; успіх свідчить про стабільність саме цих виконань.')]
for i,(q,a) in enumerate(answers,1):
    question=p(f'{i}. {q}',bold=True); question.paragraph_format.keep_with_next=True
    p(a)
h('Джерела',center=True)
for i,s in enumerate(['Методичні вказівки «Лабораторна 8_Page Object фікстури та дані.docx».','Власний код лабораторних № 6 і № 7; незмінені копії в baseline.','Приклад оформлення: звіт Теліги Олександра Михайловича до лабораторної № 8. Чужі результати не використано як власні.','Playwright. Fixtures. https://playwright.dev/docs/test-fixtures','Playwright. Authentication. https://playwright.dev/docs/auth','Faker. Usage. https://fakerjs.dev/guide/usage.html'],1): p(f'{i}. {s}')
out=ROOT/'Лабораторна_8_Жуков_Михайло_Варіант_1.docx'; doc.save(out)
(ROOT/'Лабораторна_8_Жуков_Михайло_Варіант_1.md').write_text('\n'.join(md),encoding='utf-8')
(ROOT/'artifacts/report-counts.json').write_text(json.dumps(counts,ensure_ascii=False),encoding='utf-8')
print(out)
