grammar ComplexDeclaration;

/*
 * Ограниченное подмножество объявлений комплексных чисел языка Go.
 *
 * Синтаксис объявления намеренно соответствует грамматике из отчёта:
 *
 *     var <identifier> complex64|complex128 = <number>i
 *     var <identifier> complex64|complex128 = <number> +/- <number>i
 *
 * В документе дополнительно разрешены package-строки, комментарии и пустые
 * строки. Это позволяет запускать анализатор на обычном файле из examples,
 * не расширяя грамматику самого объявления.
 */

document
    : (packageLine | commentLine | blankLine)* declarationLine
      (packageLine | declarationLine | commentLine | blankLine)* EOF
    ;

packageLine
    : WS* PACKAGE WS+ IDENTIFIER WS* NEWLINE
    ;

declarationLine
    : WS* VAR WS+ IDENTIFIER WS+ typeName WS* ASSIGN WS* complexLiteral WS* NEWLINE
    ;

commentLine
    : WS* LINE_COMMENT NEWLINE
    ;

blankLine
    : WS* NEWLINE
    ;

typeName
    : COMPLEX128
    | COMPLEX64
    ;

complexLiteral
    : SIGN? NUMBER imaginaryUnit
    | SIGN? NUMBER WS* SIGN WS* NUMBER imaginaryUnit
    ;

/* Обозначение i остаётся IDENTIFIER, чтобы имя переменной i было допустимо. */
imaginaryUnit
    : {self._input.LT(1).text == "i"}? IDENTIFIER
    ;

VAR       : 'var';
PACKAGE   : 'package';
COMPLEX128: 'complex128';
COMPLEX64 : 'complex64';
ASSIGN    : '=';
SIGN      : '+' | '-';
NUMBER    : [0-9]+ ('.' [0-9]+)?;
IDENTIFIER: [a-zA-Z_] [a-zA-Z0-9_]*;
LINE_COMMENT: '//' ~[\r\n]*;
NEWLINE   : '\r'? '\n';
WS        : [ \t]+;
UNKNOWN   : .;
