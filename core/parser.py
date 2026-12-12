"""Синтаксический анализ объявлений комплексных чисел.

Формальная грамматика находится в ``grammar/ComplexDeclaration.g4``.
Python-классы ANTLR генерируются из неё в ``core/antlr_generated``. Этот
модуль не зависит от Tkinter и предоставляет простой интерфейс для GUI:

    errors = parse_document(text)

Ошибочная строка является точкой восстановления. После диагностики она
пропускается до следующей строки — это строковый вариант метода Айронса для
редактора, где каждая строка является отдельным объявлением.
"""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable

from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener


from .antlr_generated.ComplexDeclarationLexer import ComplexDeclarationLexer
from .antlr_generated.ComplexDeclarationParser import ComplexDeclarationParser


@dataclass(frozen=True)
class ParseError:
    """Диагностика синтаксической ошибки.

    ``line`` начинается с 1, ``column`` — с 0, как в Tkinter и ANTLR.
    ``fragment`` содержит фрагмент, отброшенный при восстановлении.
    """

    line: int
    column: int
    message: str
    fragment: str = ""

    @property
    def index(self) -> int:
        """Номер позиции в пределах строки, удобный для подсветки."""
        return self.column

    def format(self) -> str:
        location = f"Строка {self.line}, столбец {self.column + 1}"
        result = f"{location}: {self.message}"
        if self.fragment:
            result += f" (отброшен фрагмент: «{self.fragment}»)"
        return result


class _DiagnosticListener(ErrorListener):
    """Собирает сообщения ANTLR вместо вывода в stderr."""

    def __init__(self) -> None:
        super().__init__()
        self.items: list[tuple[int, int, str]] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        item = (line, column, msg)
        if item not in self.items:
            self.items.append(item)


def parse_document(text: str) -> list[ParseError]:
    """Проверить текст редактора и вернуть все найденные ошибки.

    Поддерживаются строки ``package``, комментарии и пустые строки. Все
    остальные непустые строки должны быть объявлениями из грамматики.
    """

    errors: list[ParseError] = []
    declaration_candidate_seen = False
    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.rstrip("\r")
        stripped = line.lstrip(" \t")
        if not stripped or stripped.startswith("//"):
            continue

        if re.match(r"package(?:[ \t]|$)", stripped):
            rule_name = "packageLine"
        else:
            declaration_candidate_seen = True
            rule_name = "declarationLine"

        diagnostics = _parse_line(line, rule_name)
        if not diagnostics:
            continue

        for column, message in diagnostics:
            fragment = line[column:].strip()
            errors.append(ParseError(line_number, column, _russian_message(message), fragment))

    if not declaration_candidate_seen:
        errors.append(ParseError(1, 0, "ожидалось хотя бы одно объявление комплексного числа"))
    return errors


def _parse_line(line: str, rule_name: str) -> list[tuple[int, str]]:
    """Запустить ANTLR на одной строке и вернуть локальные диагностики."""

    source = InputStream(line + "\n")
    lexer = ComplexDeclarationLexer(source)
    lexer_listener = _DiagnosticListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexer_listener)

    tokens = CommonTokenStream(lexer)
    parser = ComplexDeclarationParser(tokens)
    parser_listener = _DiagnosticListener()
    parser.removeErrorListeners()
    parser.addErrorListener(parser_listener)

    getattr(parser, rule_name)()
    if parser.getCurrentToken().type != Token.EOF:
        token = parser.getCurrentToken()
        parser_listener.items.append(
            (token.line, token.column, f"неожиданный фрагмент «{token.text}»")
        )

    diagnostics = list(lexer_listener.items) + list(parser_listener.items)
    if not diagnostics:
        return []

    # Один ошибочный фрагмент привязывается к текущей строке. Остаток строки
    # отбрасывается до следующей строки — это и есть точка восстановления.
    _line, column, message = min(diagnostics, key=lambda item: item[1])
    return [(column, message)]


def _russian_message(message: str) -> str:
    """Сделать стандартную диагностику ANTLR понятнее пользователю."""

    if "failed predicate" in message and "text == \"i\"" in message:
        return "ожидался завершающий символ «i»"
    if message.startswith("mismatched input"):
        return f"синтаксическая ошибка: {message}"
    if message.startswith("no viable alternative"):
        return f"неожиданная последовательность символов: {message}"
    if message.startswith("missing"):
        return f"пропущен обязательный элемент: {message}"
    if message.startswith("extraneous input"):
        return f"лишний символ или фрагмент: {message}"
    if message.startswith("неожиданный фрагмент"):
        return message
    return f"синтаксическая ошибка: {message}"


def format_errors(errors: Iterable[ParseError]) -> list[str]:
    """Подготовить диагностики для вывода в область результатов."""
    return [error.format() for error in errors]
