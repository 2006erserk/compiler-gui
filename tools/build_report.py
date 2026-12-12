"""Сборка итогового Word-отчёта по практической работе."""

from __future__ import annotations

from pathlib import Path
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = ROOT / "report" / "Объявление комплексного числа в языке Go 1.3.1.docx"


def set_cell_text(cell, text: str, bold: bool = False) -> None:
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.paragraph_format.space_after = Pt(0)
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_cell_shading(cell, fill: str) -> None:
    properties = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    properties.append(shading)


def add_page_number(paragraph) -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instruction = OxmlElement("w:instrText")
    instruction.set(qn("xml:space"), "preserve")
    instruction.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend((begin, instruction, separate, text, end))


def configure_document(document: Document) -> None:
    section = document.sections[0]
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(3)
    section.right_margin = Cm(1.5)

    normal = document.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(14)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.first_line_indent = Cm(1.25)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for name, size in (("Heading 1", 14), ("Heading 2", 14), ("Heading 3", 14)):
        style = document.styles[name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        style.font.size = Pt(size)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(10)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.keep_with_next = True

    code = document.styles.add_style("Report Code", 1)
    code.font.name = "Courier New"
    code._element.rPr.rFonts.set(qn("w:eastAsia"), "Courier New")
    code.font.size = Pt(9)
    code.paragraph_format.left_indent = Cm(0.5)
    code.paragraph_format.right_indent = Cm(0.2)
    code.paragraph_format.space_after = Pt(4)
    code.paragraph_format.line_spacing = 1.0

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.paragraph_format.first_line_indent = Cm(0)
    footer.add_run("Страница ").font.name = "Times New Roman"
    add_page_number(footer)


def add_paragraph(document: Document, text: str, *, first_line: bool = True,
                  alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=Pt(6)):
    paragraph = document.add_paragraph()
    paragraph.alignment = alignment
    paragraph.paragraph_format.line_spacing = 1.5
    paragraph.paragraph_format.space_after = space_after
    paragraph.paragraph_format.first_line_indent = Cm(1.25) if first_line else Cm(0)
    paragraph.add_run(text)
    return paragraph


def add_bullets(document: Document, items: list[str]) -> None:
    for item in items:
        paragraph = document.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.left_indent = Cm(1.25)
        paragraph.paragraph_format.first_line_indent = Cm(-0.5)
        paragraph.paragraph_format.line_spacing = 1.5
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.add_run(item)


def add_code(document: Document, text: str) -> None:
    paragraph = document.add_paragraph(style="Report Code")
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.add_run(text.rstrip("\n"))


def add_caption(document: Document, text: str) -> None:
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.add_run(text)


def add_table(document: Document, headers: list[str], rows: list[list[str]]) -> None:
    table = document.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for cell, header in zip(table.rows[0].cells, headers):
        set_cell_text(cell, header, bold=True)
        set_cell_shading(cell, "D9EAF7")
    for row in rows:
        cells = table.add_row().cells
        for cell, value in zip(cells, row):
            set_cell_text(cell, value)
    document.add_paragraph().paragraph_format.space_after = Pt(0)


def add_section(document: Document, title: str, level: int = 1) -> None:
    paragraph = document.add_heading(title, level=level)
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_toc(document: Document) -> None:
    add_section(document, "СОДЕРЖАНИЕ", level=1)
    entries = [
        "ВВЕДЕНИЕ",
        "1 Постановка задачи",
        "2 Разработка грамматики",
        "3 Классификация грамматики",
        "4 Метод анализа",
        "5 Программная реализация",
        "6 Диагностика и нейтрализация ошибок",
        "7 Тестовые примеры",
        "8 Листинг ключевых частей программы",
        "ЗАКЛЮЧЕНИЕ",
        "СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ",
        "ПРИЛОЖЕНИЕ А – Руководство пользователя",
        "ПРИЛОЖЕНИЕ Б – Информация о программе и запуске",
    ]
    for index, entry in enumerate(entries, start=1):
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.left_indent = Cm(0.5 if entry[:1].isdigit() else 0)
        paragraph.paragraph_format.space_after = Pt(2)
        paragraph.add_run(entry)
    document.add_page_break()


def build_report() -> None:
    document = Document()
    configure_document(document)

    title = document.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.first_line_indent = Cm(0)
    title.paragraph_format.space_after = Pt(20)
    title.add_run("ОТЧЁТ\n").bold = True
    title.add_run("по практической работе\n")
    title.add_run("«Объявление комплексного числа в языке Go»").bold = True

    add_paragraph(document, "Дисциплина: «Методы трансляции, спецификации и верификации программ»",
                  first_line=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(document, "Выполнил: Снурницин Ярослав Евгеньевич, группа 24206",
                  first_line=False, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(document, "Новосибирск, 2026", first_line=False,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    document.add_page_break()

    add_toc(document)

    add_section(document, "ВВЕДЕНИЕ")
    add_paragraph(document, "Цель практической работы — разработать программную реализацию синтаксического анализа ограниченного подмножества объявлений комплексных чисел языка Go. Для решения задачи необходимо задать автоматную грамматику, определить её класс по иерархии Хомского, реализовать анализатор на основе ANTLR и подключить его к графическому текстовому редактору.")
    add_paragraph(document, "В работе рассматриваются объявления с явным типом complex64 или complex128 и обязательной инициализацией. Анализатор должен находить синтаксические ошибки, указывать их положение и продолжать проверку последующих строк после восстановления.")
    add_paragraph(document, "Практическая реализация выполнена на Python 3 с использованием Tkinter/ttk для интерфейса и ANTLR 4 для формальной грамматики и генерации Python-классов парсера.")
    add_bullets(document, [
        "постановка задачи и ограничений рассматриваемого подмножества Go;",
        "формальное описание грамматики G[<D>] и её классификация;",
        "описание конечного автомата, ANTLR-грамматики и метода анализа;",
        "диагностика и нейтрализация ошибок методом Айронса;",
        "тестирование и описание подключения парсера к редактору.",
    ])

    add_section(document, "1 Постановка задачи")
    add_paragraph(document, "Комплексное число в рассматриваемом подмножестве языка Go записывается как действительная часть и мнимая часть с суффиксом i. Для переменных комплексного типа используются встроенные типы complex64 и complex128. Объявление имеет вид:")
    add_code(document, "var имя_переменной complex64|complex128 = значение")
    add_paragraph(document, "В соответствии с грамматикой корректными являются, например, следующие записи:")
    add_code(document, "var z complex128 = 3 + 4i\nvar a complex64 = 2.5 - 1.5i\nvar b complex128 = 5i\nvar c complex64 = -3 + 2i")
    add_paragraph(document, "Идентификатор начинается с латинской буквы или символа подчёркивания и может продолжаться латинскими буквами, цифрами и символом подчёркивания. Числа могут быть целыми или десятичными с обязательными цифрами после точки. Экспоненциальная запись, скобочные выражения, неявное объявление и другие конструкции полного языка Go в работу не входят.")
    add_paragraph(document, "При анализе файла допускаются пустые строки, строки-комментарии и строка package имя. Они являются оболочкой исходного файла и не изменяют грамматику самого объявления.")

    add_section(document, "2 Разработка грамматики")
    add_paragraph(document, "Определим грамматику объявления комплексного числа G[<D>] в нотации Хомского. Начальным нетерминалом является <D>. В записи ниже ℓ обозначает одну латинскую букву, d — одну десятичную цифру, а □ — пробел:")
    add_code(document, """<D>   → v<K1>
<K1>  → a<K2>
<K2>  → r<W1>
<W1>  → □<N0>
<N0>  → □<N0> | ℓ<N> | _<N>
<N>   → ℓ<N> | d<N> | _<N> | □<W2>
<W2>  → □<W2> | c<C1>
<C1>  → o<C2>       <C2> → m<C3>
<C3>  → p<C4>       <C4> → l<C5>
<C5>  → e<C6>       <C6> → x<C7>
<C7>  → 6<C8> | 1<C9>
<C8>  → 4<A>        <C9> → 2<C10>
<C10> → 8<A>
<A>   → □<A> | =<V>
<V>   → □<V> | +<S> | -<S> | d<R>
<S>   → d<R>
<R>   → d<R> | .<R1> | i | +<I0> | -<I0> | □<OP>
<R1>  → d<R2>
<R2>  → d<R2> | i | +<I0> | -<I0> | □<OP>
<OP>  → □<OP> | +<I0> | -<I0>
<I0>  → □<I0> | d<I>
<I>   → d<I> | .<I1> | i
<I1>  → d<I2>
<I2>  → d<I2> | i""")
    add_paragraph(document, "Правила последовательно распознают ключевое слово var, идентификатор, тип complex64 или complex128, знак присваивания, действительную часть и мнимую часть. Четыре пути завершения по символу i соответствуют целой мнимой части, десятичной мнимой части, целой действительной и мнимой частям, а также десятичной действительной и мнимой частям.")
    add_paragraph(document, "В исходной ANTLR-грамматике составные ключевые слова и числа задаются лексическими правилами, а правило complexLiteral задаёт два основных варианта значения: число с суффиксом i либо действительная часть, знак, мнимая часть и суффикс i.")
    add_code(document, """complexLiteral
    : SIGN? NUMBER imaginaryUnit
    | SIGN? NUMBER WS* SIGN WS* NUMBER imaginaryUnit
    ;

imaginaryUnit
    : {self._input.LT(1).text == \"i\"}? IDENTIFIER
    ;""")

    add_section(document, "3 Классификация грамматики")
    add_paragraph(document, "Согласно классификации Хомского грамматика G[<D>] является регулярной, или автоматной грамматикой типа 3. После раскрытия обозначений ℓ и d каждая продукция имеет вид A → aB либо A → a, где A и B — нетерминалы, а a — один терминальный символ.")
    add_paragraph(document, "В правой части продукции находится не более одного нетерминала, причём он располагается справа от терминала. Следовательно, продукции являются праволинейными. Для распознавания предложений грамматики достаточно конечного автомата, а каждому нетерминалу можно сопоставить состояние автомата.")
    add_paragraph(document, "ANTLR-грамматика использует более компактные лексические обозначения NUMBER, IDENTIFIER и SIGN, но задаёт тот же ограниченный язык объявлений. Сгенерированный ANTLR-парсер применяется как практическая реализация распознавания.")

    add_section(document, "4 Метод анализа")
    add_paragraph(document, "Метод анализа основан на конечном автомате. Начальное состояние D распознаёт символы ключевого слова var. Далее автомат проходит состояния идентификатора, ключевого слова типа, присваивания и числового значения. Принимающие состояния F1–F4 достигаются после чтения завершающего символа i и конца объявления.")
    image = ROOT / "docs" / "automaton.png"
    if image.exists():
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.add_run().add_picture(str(image), width=Cm(17))
        add_caption(document, "Рисунок 1 – Граф конечного автомата для грамматики G[<D>]")
    add_paragraph(document, "Алгоритм анализа состоит из следующих шагов:")
    add_bullets(document, [
        "установить начальное состояние и указатель на начало строки;",
        "считать очередной токен и выполнить допустимый переход;",
        "при отсутствии перехода зафиксировать ошибку с координатами;",
        "при достижении принимающего состояния проверить наличие завершающего символа i и конец строки;",
        "после ошибки пропустить ошибочный остаток строки и продолжить анализ со следующей строки.",
    ])
    add_paragraph(document, "В реализации ANTLR лексер выделяет токены, а parser проверяет их последовательность по правилам grammar/ComplexDeclaration.g4. Обёртка core/parser.py запускает правило для каждой строки, чтобы координаты ошибок соответствовали строкам редактора.")

    add_section(document, "5 Программная реализация")
    add_paragraph(document, "Синтаксический анализатор изолирован от Tkinter. Основной интерфейс функции имеет вид parse_document(text) → list[ParseError]. Это позволяет тестировать грамматику отдельно от графического интерфейса.")
    add_table(document, ["Файл", "Назначение"], [
        ["grammar/ComplexDeclaration.g4", "исходная грамматика ANTLR"],
        ["core/antlr_generated/", "сгенерированные Lexer/Parser-классы Python"],
        ["core/parser.py", "запуск анализа, диагностика и восстановление"],
        ["gui/app.py", "команда «Пуск» и вывод результатов"],
        ["gui/output.py", "вывод ошибок и переход по щелчку"],
        ["gui/editor.py", "перемещение курсора к строке и столбцу ошибки"],
        ["tests/test_parser.py", "тесты корректных и ошибочных цепочек"],
    ])
    add_paragraph(document, "После нажатия «Пуск» текст редактора передаётся в parse_document. При отсутствии ошибок область результатов содержит сообщение «Ошибок нет». Иначе выводится количество ошибок и список диагностик с номером строки и столбца. Сообщения об ошибках являются активными: щелчок по ним перемещает курсор в редакторе.")

    add_section(document, "6 Диагностика и нейтрализация ошибок")
    add_paragraph(document, "Для диагностики используется стандартный механизм ANTLR ErrorListener. Из сообщения ANTLR формируется русскоязычная диагностика с указанием строки и столбца. Например: «Строка 1, столбец 25: синтаксическая ошибка: ожидался суффикс i».")
    add_paragraph(document, "Нейтрализация выполнена по методу Айронса. В строковом варианте анализатора после обнаружения первого ошибочного фрагмента остаток текущей строки считается ошибочным и отбрасывается до символа конца строки. Следующая строка является точкой синхронизации, поэтому одна ошибка не блокирует проверку последующих объявлений.")
    add_paragraph(document, "Такой вариант восстановления соответствует структуре исходного текста редактора: одно объявление занимает одну строку. Для каждой ошибки сохраняется её строка, столбец, текст сообщения и отброшенный фрагмент.")

    add_section(document, "7 Тестовые примеры")
    add_paragraph(document, "Проверены четыре примера из постановки задачи, дополнительные допустимые варианты и ошибки, для которых проверяется продолжение анализа следующей строки.")
    add_table(document, ["№", "Входная строка", "Результат"], [
        ["1", "var z complex128 = 3 + 4i", "корректно"],
        ["2", "var a complex64 = 2.5 - 1.5i", "корректно"],
        ["3", "var b complex128 = 5i", "корректно"],
        ["4", "var c complex64 = -3 + 2i", "корректно"],
        ["5", "var z complex128 = 3 + 4", "ошибка: отсутствует i"],
        ["6", "var z complex128 = .5i", "ошибка: недопустимое начало числа"],
        ["7", "var z complex32 = 1i", "ошибка: неизвестный тип"],
        ["8", "ошибка\nvar z complex128 = 3 + 4i", "ошибка в первой строке, вторая проверяется"],
    ])
    add_paragraph(document, "Автоматические тесты tests/test_parser.py проверяют корректные объявления, файл с package и комментариями, координаты ошибки, восстановление после ошибочной строки, пустой документ и неподдерживаемые формы чисел.")

    add_section(document, "8 Листинг ключевых частей программы")
    add_paragraph(document, "Полный исходный код проекта находится в каталоге репозитория. Ниже приведены исходная ANTLR-грамматика и Python-обёртка, непосредственно участвующие в синтаксическом анализе.")
    add_section(document, "8.1 ANTLR-грамматика", level=2)
    add_code(document, (ROOT / "grammar" / "ComplexDeclaration.g4").read_text(encoding="utf-8"))
    add_section(document, "8.2 Обёртка парсера", level=2)
    add_code(document, (ROOT / "core" / "parser.py").read_text(encoding="utf-8"))
    add_section(document, "8.3 Подключение команды «Пуск»", level=2)
    add_code(document, """def run_analysis(self):
    errors = parse_document(self.editor.get_text())
    self.output.clear()
    if not errors:
        self.output.append(\"Ошибок нет.\")
        return
    self.output.append(f\"Обнаружено ошибок: {len(errors)}\")
    for error, message in zip(errors, format_errors(errors)):
        self.output.append_error(
            message,
            lambda error=error: self.editor.go_to(error.line, error.column),
        )""")

    add_section(document, "ЗАКЛЮЧЕНИЕ")
    add_paragraph(document, "В результате работы разработана автоматная грамматика ограниченного подмножества объявлений комплексных чисел языка Go и определён её тип 3 по классификации Хомского. На основе грамматики создана ANTLR-грамматика, сгенерированы Python-классы лексера и парсера, а также реализована обёртка для анализа содержимого редактора.")
    add_paragraph(document, "Парсер подключён к графическому интерфейсу через команду «Пуск». Реализованы диагностика с координатами, вывод сообщений в область результатов, переход к ошибке по щелчку и восстановление методом Айронса на границе строки. Автоматические тесты покрывают корректные объявления и основные классы синтаксических ошибок.")
    add_paragraph(document, "Таким образом, проект перешёл от подготовительного этапа GUI к рабочему прототипу языкового процессора. Дополнительными направлениями развития остаются содержание меню «Текст», подсветка синтаксиса, нумерация строк, вкладки и поддержка более полного синтаксиса Go.")

    add_section(document, "СПИСОК ИСПОЛЬЗОВАННЫХ ИСТОЧНИКОВ")
    add_paragraph(document, "1. The Go Programming Language Specification [Электронный ресурс]. URL: https://go.dev/ref/spec (дата обращения: 12.12.2026).", first_line=False)
    add_paragraph(document, "2. ANTLR 4 Documentation [Электронный ресурс]. URL: https://www.antlr.org/ (дата обращения: 12.12.2026).", first_line=False)
    add_paragraph(document, "3. Шорников Ю. В. Теория и практика языковых процессоров: учебное пособие. Новосибирск: Изд-во НГТУ.", first_line=False)
    add_paragraph(document, "4. Учебно-методические материалы по дисциплине «Методы трансляции, спецификации и верификации программ».", first_line=False)
    add_paragraph(document, "5. Репозиторий проекта Go Complex Declaration Editor: https://github.com/2006erserk/compiler-gui.", first_line=False)

    document.add_page_break()
    add_section(document, "ПРИЛОЖЕНИЕ А")
    add_section(document, "Руководство пользователя", level=2)
    add_paragraph(document, "Программа запускается командой python3 main.py. Главное окно содержит меню, панель инструментов, область редактирования и область результатов. Команды работы с файлами и редактирования работают так же, как в обычном текстовом редакторе.")
    add_paragraph(document, "Для проверки откройте examples/declarations.go и нажмите «Пуск». Если все четыре строки соответствуют грамматике, в области результатов появится «Ошибок нет». Для проверки восстановления добавьте ошибочную строку перед корректной: анализатор покажет ошибку первой строки и продолжит проверку второй.")
    add_bullets(document, [
        "«Создать», «Открыть», «Сохранить» — операции с документами;",
        "«Отменить», «Повторить», «Вырезать», «Копировать», «Вставить» — операции редактирования;",
        "«Пуск» — запуск синтаксического анализатора;",
        "«Вызов справки» (F1) — открытие руководства пользователя;",
        "«О программе» — сведения о приложении и среде выполнения.",
    ])
    add_paragraph(document, "Область результатов доступна только для чтения. Диагностики ошибок выделяются цветом и являются активными: щелчок по строке сообщения переводит курсор к соответствующей позиции в редакторе.")

    document.add_page_break()
    add_section(document, "ПРИЛОЖЕНИЕ Б")
    add_section(document, "Информация о программе и порядке её запуска", level=2)
    add_table(document, ["Параметр", "Значение"], [
        ["Название", "Go Complex Declaration Editor"],
        ["Язык реализации", "Python 3"],
        ["Графический интерфейс", "Tkinter / ttk"],
        ["Синтаксический анализ", "ANTLR 4.13.2, Python runtime"],
        ["Операционная система", "Linux / Ubuntu"],
        ["Автор", "Снурницин Ярослав Евгеньевич"],
        ["Группа", "24206"],
    ])
    add_paragraph(document, "Установка зависимостей выполняется командами:", first_line=False)
    add_code(document, "sudo apt install python3 python3-tk\npython3 -m pip install -r requirements.txt")
    add_paragraph(document, "Запуск из исходного кода:", first_line=False)
    add_code(document, "python3 main.py")
    add_paragraph(document, "Для автономной сборки используется скрипт build.sh. Он устанавливает зависимости из requirements-build.txt и создаёт dist/go-complex-editor с помощью PyInstaller.")
    add_paragraph(document, "Папки проекта: core содержит логику файлов и парсера, gui — интерфейс, grammar — исходную ANTLR-грамматику, core/antlr_generated — сгенерированный код, tests — автоматические тесты, examples — тестовый файл объявлений.")

    document.save(REPORT_PATH)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    build_report()
    print(REPORT_PATH)
