# Generated from grammar/ComplexDeclaration.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,12,147,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,1,0,1,0,5,0,20,8,0,10,0,12,0,23,9,0,1,0,1,0,1,0,1,
        0,1,0,5,0,30,8,0,10,0,12,0,33,9,0,1,0,1,0,1,1,5,1,38,8,1,10,1,12,
        1,41,9,1,1,1,1,1,4,1,45,8,1,11,1,12,1,46,1,1,1,1,5,1,51,8,1,10,1,
        12,1,54,9,1,1,1,1,1,1,2,5,2,59,8,2,10,2,12,2,62,9,2,1,2,1,2,4,2,
        66,8,2,11,2,12,2,67,1,2,1,2,4,2,72,8,2,11,2,12,2,73,1,2,1,2,5,2,
        78,8,2,10,2,12,2,81,9,2,1,2,1,2,5,2,85,8,2,10,2,12,2,88,9,2,1,2,
        1,2,5,2,92,8,2,10,2,12,2,95,9,2,1,2,1,2,1,3,5,3,100,8,3,10,3,12,
        3,103,9,3,1,3,1,3,1,3,1,4,5,4,109,8,4,10,4,12,4,112,9,4,1,4,1,4,
        1,5,1,5,1,6,3,6,119,8,6,1,6,1,6,1,6,3,6,124,8,6,1,6,1,6,5,6,128,
        8,6,10,6,12,6,131,9,6,1,6,1,6,5,6,135,8,6,10,6,12,6,138,9,6,1,6,
        1,6,3,6,142,8,6,1,7,1,7,1,7,1,7,0,0,8,0,2,4,6,8,10,12,14,0,1,1,0,
        3,4,161,0,21,1,0,0,0,2,39,1,0,0,0,4,60,1,0,0,0,6,101,1,0,0,0,8,110,
        1,0,0,0,10,115,1,0,0,0,12,141,1,0,0,0,14,143,1,0,0,0,16,20,3,2,1,
        0,17,20,3,6,3,0,18,20,3,8,4,0,19,16,1,0,0,0,19,17,1,0,0,0,19,18,
        1,0,0,0,20,23,1,0,0,0,21,19,1,0,0,0,21,22,1,0,0,0,22,24,1,0,0,0,
        23,21,1,0,0,0,24,31,3,4,2,0,25,30,3,2,1,0,26,30,3,4,2,0,27,30,3,
        6,3,0,28,30,3,8,4,0,29,25,1,0,0,0,29,26,1,0,0,0,29,27,1,0,0,0,29,
        28,1,0,0,0,30,33,1,0,0,0,31,29,1,0,0,0,31,32,1,0,0,0,32,34,1,0,0,
        0,33,31,1,0,0,0,34,35,5,0,0,1,35,1,1,0,0,0,36,38,5,11,0,0,37,36,
        1,0,0,0,38,41,1,0,0,0,39,37,1,0,0,0,39,40,1,0,0,0,40,42,1,0,0,0,
        41,39,1,0,0,0,42,44,5,2,0,0,43,45,5,11,0,0,44,43,1,0,0,0,45,46,1,
        0,0,0,46,44,1,0,0,0,46,47,1,0,0,0,47,48,1,0,0,0,48,52,5,8,0,0,49,
        51,5,11,0,0,50,49,1,0,0,0,51,54,1,0,0,0,52,50,1,0,0,0,52,53,1,0,
        0,0,53,55,1,0,0,0,54,52,1,0,0,0,55,56,5,10,0,0,56,3,1,0,0,0,57,59,
        5,11,0,0,58,57,1,0,0,0,59,62,1,0,0,0,60,58,1,0,0,0,60,61,1,0,0,0,
        61,63,1,0,0,0,62,60,1,0,0,0,63,65,5,1,0,0,64,66,5,11,0,0,65,64,1,
        0,0,0,66,67,1,0,0,0,67,65,1,0,0,0,67,68,1,0,0,0,68,69,1,0,0,0,69,
        71,5,8,0,0,70,72,5,11,0,0,71,70,1,0,0,0,72,73,1,0,0,0,73,71,1,0,
        0,0,73,74,1,0,0,0,74,75,1,0,0,0,75,79,3,10,5,0,76,78,5,11,0,0,77,
        76,1,0,0,0,78,81,1,0,0,0,79,77,1,0,0,0,79,80,1,0,0,0,80,82,1,0,0,
        0,81,79,1,0,0,0,82,86,5,5,0,0,83,85,5,11,0,0,84,83,1,0,0,0,85,88,
        1,0,0,0,86,84,1,0,0,0,86,87,1,0,0,0,87,89,1,0,0,0,88,86,1,0,0,0,
        89,93,3,12,6,0,90,92,5,11,0,0,91,90,1,0,0,0,92,95,1,0,0,0,93,91,
        1,0,0,0,93,94,1,0,0,0,94,96,1,0,0,0,95,93,1,0,0,0,96,97,5,10,0,0,
        97,5,1,0,0,0,98,100,5,11,0,0,99,98,1,0,0,0,100,103,1,0,0,0,101,99,
        1,0,0,0,101,102,1,0,0,0,102,104,1,0,0,0,103,101,1,0,0,0,104,105,
        5,9,0,0,105,106,5,10,0,0,106,7,1,0,0,0,107,109,5,11,0,0,108,107,
        1,0,0,0,109,112,1,0,0,0,110,108,1,0,0,0,110,111,1,0,0,0,111,113,
        1,0,0,0,112,110,1,0,0,0,113,114,5,10,0,0,114,9,1,0,0,0,115,116,7,
        0,0,0,116,11,1,0,0,0,117,119,5,6,0,0,118,117,1,0,0,0,118,119,1,0,
        0,0,119,120,1,0,0,0,120,121,5,7,0,0,121,142,3,14,7,0,122,124,5,6,
        0,0,123,122,1,0,0,0,123,124,1,0,0,0,124,125,1,0,0,0,125,129,5,7,
        0,0,126,128,5,11,0,0,127,126,1,0,0,0,128,131,1,0,0,0,129,127,1,0,
        0,0,129,130,1,0,0,0,130,132,1,0,0,0,131,129,1,0,0,0,132,136,5,6,
        0,0,133,135,5,11,0,0,134,133,1,0,0,0,135,138,1,0,0,0,136,134,1,0,
        0,0,136,137,1,0,0,0,137,139,1,0,0,0,138,136,1,0,0,0,139,140,5,7,
        0,0,140,142,3,14,7,0,141,118,1,0,0,0,141,123,1,0,0,0,142,13,1,0,
        0,0,143,144,4,7,0,0,144,145,5,8,0,0,145,15,1,0,0,0,20,19,21,29,31,
        39,46,52,60,67,73,79,86,93,101,110,118,123,129,136,141
    ]

class ComplexDeclarationParser ( Parser ):

    grammarFileName = "ComplexDeclaration.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "'package'", "'complex128'", 
                     "'complex64'", "'='" ]

    symbolicNames = [ "<INVALID>", "VAR", "PACKAGE", "COMPLEX128", "COMPLEX64", 
                      "ASSIGN", "SIGN", "NUMBER", "IDENTIFIER", "LINE_COMMENT", 
                      "NEWLINE", "WS", "UNKNOWN" ]

    RULE_document = 0
    RULE_packageLine = 1
    RULE_declarationLine = 2
    RULE_commentLine = 3
    RULE_blankLine = 4
    RULE_typeName = 5
    RULE_complexLiteral = 6
    RULE_imaginaryUnit = 7

    ruleNames =  [ "document", "packageLine", "declarationLine", "commentLine", 
                   "blankLine", "typeName", "complexLiteral", "imaginaryUnit" ]

    EOF = Token.EOF
    VAR=1
    PACKAGE=2
    COMPLEX128=3
    COMPLEX64=4
    ASSIGN=5
    SIGN=6
    NUMBER=7
    IDENTIFIER=8
    LINE_COMMENT=9
    NEWLINE=10
    WS=11
    UNKNOWN=12

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class DocumentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declarationLine(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ComplexDeclarationParser.DeclarationLineContext)
            else:
                return self.getTypedRuleContext(ComplexDeclarationParser.DeclarationLineContext,i)


        def EOF(self):
            return self.getToken(ComplexDeclarationParser.EOF, 0)

        def packageLine(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ComplexDeclarationParser.PackageLineContext)
            else:
                return self.getTypedRuleContext(ComplexDeclarationParser.PackageLineContext,i)


        def commentLine(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ComplexDeclarationParser.CommentLineContext)
            else:
                return self.getTypedRuleContext(ComplexDeclarationParser.CommentLineContext,i)


        def blankLine(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(ComplexDeclarationParser.BlankLineContext)
            else:
                return self.getTypedRuleContext(ComplexDeclarationParser.BlankLineContext,i)


        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_document

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDocument" ):
                listener.enterDocument(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDocument" ):
                listener.exitDocument(self)




    def document(self):

        localctx = ComplexDeclarationParser.DocumentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_document)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 21
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,1,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 19
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,0,self._ctx)
                    if la_ == 1:
                        self.state = 16
                        self.packageLine()
                        pass

                    elif la_ == 2:
                        self.state = 17
                        self.commentLine()
                        pass

                    elif la_ == 3:
                        self.state = 18
                        self.blankLine()
                        pass

             
                self.state = 23
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,1,self._ctx)

            self.state = 24
            self.declarationLine()
            self.state = 31
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 3590) != 0):
                self.state = 29
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
                if la_ == 1:
                    self.state = 25
                    self.packageLine()
                    pass

                elif la_ == 2:
                    self.state = 26
                    self.declarationLine()
                    pass

                elif la_ == 3:
                    self.state = 27
                    self.commentLine()
                    pass

                elif la_ == 4:
                    self.state = 28
                    self.blankLine()
                    pass


                self.state = 33
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 34
            self.match(ComplexDeclarationParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PackageLineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PACKAGE(self):
            return self.getToken(ComplexDeclarationParser.PACKAGE, 0)

        def IDENTIFIER(self):
            return self.getToken(ComplexDeclarationParser.IDENTIFIER, 0)

        def NEWLINE(self):
            return self.getToken(ComplexDeclarationParser.NEWLINE, 0)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.WS)
            else:
                return self.getToken(ComplexDeclarationParser.WS, i)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_packageLine

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPackageLine" ):
                listener.enterPackageLine(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPackageLine" ):
                listener.exitPackageLine(self)




    def packageLine(self):

        localctx = ComplexDeclarationParser.PackageLineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_packageLine)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 36
                self.match(ComplexDeclarationParser.WS)
                self.state = 41
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 42
            self.match(ComplexDeclarationParser.PACKAGE)
            self.state = 44 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 43
                self.match(ComplexDeclarationParser.WS)
                self.state = 46 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==11):
                    break

            self.state = 48
            self.match(ComplexDeclarationParser.IDENTIFIER)
            self.state = 52
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 49
                self.match(ComplexDeclarationParser.WS)
                self.state = 54
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 55
            self.match(ComplexDeclarationParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclarationLineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VAR(self):
            return self.getToken(ComplexDeclarationParser.VAR, 0)

        def IDENTIFIER(self):
            return self.getToken(ComplexDeclarationParser.IDENTIFIER, 0)

        def typeName(self):
            return self.getTypedRuleContext(ComplexDeclarationParser.TypeNameContext,0)


        def ASSIGN(self):
            return self.getToken(ComplexDeclarationParser.ASSIGN, 0)

        def complexLiteral(self):
            return self.getTypedRuleContext(ComplexDeclarationParser.ComplexLiteralContext,0)


        def NEWLINE(self):
            return self.getToken(ComplexDeclarationParser.NEWLINE, 0)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.WS)
            else:
                return self.getToken(ComplexDeclarationParser.WS, i)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_declarationLine

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeclarationLine" ):
                listener.enterDeclarationLine(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeclarationLine" ):
                listener.exitDeclarationLine(self)




    def declarationLine(self):

        localctx = ComplexDeclarationParser.DeclarationLineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_declarationLine)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 60
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 57
                self.match(ComplexDeclarationParser.WS)
                self.state = 62
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 63
            self.match(ComplexDeclarationParser.VAR)
            self.state = 65 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 64
                self.match(ComplexDeclarationParser.WS)
                self.state = 67 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==11):
                    break

            self.state = 69
            self.match(ComplexDeclarationParser.IDENTIFIER)
            self.state = 71 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 70
                self.match(ComplexDeclarationParser.WS)
                self.state = 73 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==11):
                    break

            self.state = 75
            self.typeName()
            self.state = 79
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 76
                self.match(ComplexDeclarationParser.WS)
                self.state = 81
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 82
            self.match(ComplexDeclarationParser.ASSIGN)
            self.state = 86
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 83
                self.match(ComplexDeclarationParser.WS)
                self.state = 88
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 89
            self.complexLiteral()
            self.state = 93
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 90
                self.match(ComplexDeclarationParser.WS)
                self.state = 95
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 96
            self.match(ComplexDeclarationParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CommentLineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LINE_COMMENT(self):
            return self.getToken(ComplexDeclarationParser.LINE_COMMENT, 0)

        def NEWLINE(self):
            return self.getToken(ComplexDeclarationParser.NEWLINE, 0)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.WS)
            else:
                return self.getToken(ComplexDeclarationParser.WS, i)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_commentLine

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCommentLine" ):
                listener.enterCommentLine(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCommentLine" ):
                listener.exitCommentLine(self)




    def commentLine(self):

        localctx = ComplexDeclarationParser.CommentLineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_commentLine)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 101
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 98
                self.match(ComplexDeclarationParser.WS)
                self.state = 103
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 104
            self.match(ComplexDeclarationParser.LINE_COMMENT)
            self.state = 105
            self.match(ComplexDeclarationParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlankLineContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NEWLINE(self):
            return self.getToken(ComplexDeclarationParser.NEWLINE, 0)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.WS)
            else:
                return self.getToken(ComplexDeclarationParser.WS, i)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_blankLine

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlankLine" ):
                listener.enterBlankLine(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlankLine" ):
                listener.exitBlankLine(self)




    def blankLine(self):

        localctx = ComplexDeclarationParser.BlankLineContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_blankLine)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 110
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 107
                self.match(ComplexDeclarationParser.WS)
                self.state = 112
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 113
            self.match(ComplexDeclarationParser.NEWLINE)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TypeNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def COMPLEX128(self):
            return self.getToken(ComplexDeclarationParser.COMPLEX128, 0)

        def COMPLEX64(self):
            return self.getToken(ComplexDeclarationParser.COMPLEX64, 0)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_typeName

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTypeName" ):
                listener.enterTypeName(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTypeName" ):
                listener.exitTypeName(self)




    def typeName(self):

        localctx = ComplexDeclarationParser.TypeNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_typeName)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 115
            _la = self._input.LA(1)
            if not(_la==3 or _la==4):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComplexLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.NUMBER)
            else:
                return self.getToken(ComplexDeclarationParser.NUMBER, i)

        def imaginaryUnit(self):
            return self.getTypedRuleContext(ComplexDeclarationParser.ImaginaryUnitContext,0)


        def SIGN(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.SIGN)
            else:
                return self.getToken(ComplexDeclarationParser.SIGN, i)

        def WS(self, i:int=None):
            if i is None:
                return self.getTokens(ComplexDeclarationParser.WS)
            else:
                return self.getToken(ComplexDeclarationParser.WS, i)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_complexLiteral

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComplexLiteral" ):
                listener.enterComplexLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComplexLiteral" ):
                listener.exitComplexLiteral(self)




    def complexLiteral(self):

        localctx = ComplexDeclarationParser.ComplexLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_complexLiteral)
        self._la = 0 # Token type
        try:
            self.state = 141
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,19,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 118
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==6:
                    self.state = 117
                    self.match(ComplexDeclarationParser.SIGN)


                self.state = 120
                self.match(ComplexDeclarationParser.NUMBER)
                self.state = 121
                self.imaginaryUnit()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 123
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==6:
                    self.state = 122
                    self.match(ComplexDeclarationParser.SIGN)


                self.state = 125
                self.match(ComplexDeclarationParser.NUMBER)
                self.state = 129
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==11:
                    self.state = 126
                    self.match(ComplexDeclarationParser.WS)
                    self.state = 131
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 132
                self.match(ComplexDeclarationParser.SIGN)
                self.state = 136
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==11:
                    self.state = 133
                    self.match(ComplexDeclarationParser.WS)
                    self.state = 138
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 139
                self.match(ComplexDeclarationParser.NUMBER)
                self.state = 140
                self.imaginaryUnit()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ImaginaryUnitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(ComplexDeclarationParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return ComplexDeclarationParser.RULE_imaginaryUnit

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterImaginaryUnit" ):
                listener.enterImaginaryUnit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitImaginaryUnit" ):
                listener.exitImaginaryUnit(self)




    def imaginaryUnit(self):

        localctx = ComplexDeclarationParser.ImaginaryUnitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_imaginaryUnit)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 143
            if not self._input.LT(1).text == "i":
                from antlr4.error.Errors import FailedPredicateException
                raise FailedPredicateException(self, "self._input.LT(1).text == \"i\"")
            self.state = 144
            self.match(ComplexDeclarationParser.IDENTIFIER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[7] = self.imaginaryUnit_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def imaginaryUnit_sempred(self, localctx:ImaginaryUnitContext, predIndex:int):
            if predIndex == 0:
                return self._input.LT(1).text == "i"
         




