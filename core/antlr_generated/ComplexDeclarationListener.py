# Generated from grammar/ComplexDeclaration.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ComplexDeclarationParser import ComplexDeclarationParser
else:
    from ComplexDeclarationParser import ComplexDeclarationParser

# This class defines a complete listener for a parse tree produced by ComplexDeclarationParser.
class ComplexDeclarationListener(ParseTreeListener):

    # Enter a parse tree produced by ComplexDeclarationParser#document.
    def enterDocument(self, ctx:ComplexDeclarationParser.DocumentContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#document.
    def exitDocument(self, ctx:ComplexDeclarationParser.DocumentContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#packageLine.
    def enterPackageLine(self, ctx:ComplexDeclarationParser.PackageLineContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#packageLine.
    def exitPackageLine(self, ctx:ComplexDeclarationParser.PackageLineContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#declarationLine.
    def enterDeclarationLine(self, ctx:ComplexDeclarationParser.DeclarationLineContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#declarationLine.
    def exitDeclarationLine(self, ctx:ComplexDeclarationParser.DeclarationLineContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#commentLine.
    def enterCommentLine(self, ctx:ComplexDeclarationParser.CommentLineContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#commentLine.
    def exitCommentLine(self, ctx:ComplexDeclarationParser.CommentLineContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#blankLine.
    def enterBlankLine(self, ctx:ComplexDeclarationParser.BlankLineContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#blankLine.
    def exitBlankLine(self, ctx:ComplexDeclarationParser.BlankLineContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#typeName.
    def enterTypeName(self, ctx:ComplexDeclarationParser.TypeNameContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#typeName.
    def exitTypeName(self, ctx:ComplexDeclarationParser.TypeNameContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#complexLiteral.
    def enterComplexLiteral(self, ctx:ComplexDeclarationParser.ComplexLiteralContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#complexLiteral.
    def exitComplexLiteral(self, ctx:ComplexDeclarationParser.ComplexLiteralContext):
        pass


    # Enter a parse tree produced by ComplexDeclarationParser#imaginaryUnit.
    def enterImaginaryUnit(self, ctx:ComplexDeclarationParser.ImaginaryUnitContext):
        pass

    # Exit a parse tree produced by ComplexDeclarationParser#imaginaryUnit.
    def exitImaginaryUnit(self, ctx:ComplexDeclarationParser.ImaginaryUnitContext):
        pass



del ComplexDeclarationParser