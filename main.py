import baker
import evaluator
import structer
from utills import *

while True:
    debug = False
    _debugDict = {
        "raw": False,
        "baked": False,
        "postfix": False,
        "ast": False,
        "help": False,
    }

    source = input(">").strip()
    if source == "/e" or source == "exit":
        break
    elif source == "/c" or source == "clear":
        clearScreen()
        continue
    if source.find("about", 0, 6) == 0:
        about()
        continue
    if source.find("debug", 0, 6) == 0:
        debug = True
        if source.find("raw", 6, 10) == 6:
            debug = False
            _debugDict["raw"] = True
        if source.find("baked", 6, 12) == 6:
            debug = False
            _debugDict["baked"] = True
        if source.find("ast", 6, 10) == 6:
            debug = False
            _debugDict["ast"] = True
        if source.find("postfix", 6, 14) == 6:
            debug = False
            _debugDict["ast"] = True
        if source.find("help", 6, 11) == 6:
            debug = False
            _debugDict["help"] = True
            debugger(
                "List of debug options",
                {
                    Style.BRIGHT
                    + "  raw  "
                    + Style.NORMAL: "for debugging raw token from io stream",
                    #####################################################################
                    Style.BRIGHT
                    + " baked "
                    + Style.NORMAL: "for debugging baked token from raw token",
                    #####################################################################
                    Style.BRIGHT
                    + " postfix "
                    + Style.NORMAL: "reveal an re-order in 'postfix' order style",
                    #####################################################################
                    Style.BRIGHT + "  ast  " + Style.NORMAL: "reveal an ast structure",
                },
            )

    rawToken = list(source)

    if debug or _debugDict["raw"]:
        debugger("Raw token struct", rawToken)

    BakedToken = baker.BakeTokens(source)
    if BakedToken == None:
        error("Failed to convert to Postfix")
        continue

    if debug or _debugDict["baked"]:
        debugger("Baked token struct", BakedToken)

    PostFix = structer.ToPostFix(BakedToken)
    if PostFix == None:
        error("Failed to convert to Postfix")
        continue

    if debug or _debugDict["postfix"]:
        debugger("Postfix Order", PostFix)

    ast = structer.BuildAST(PostFix)

    if ast == None:
        error("Failed to convert to Postfix")
        continue

    if debug or _debugDict["ast"]:
        debugger("AST struct", ast)

    for i in ast:
        print(f" >> {evaluator.Evaluate(i)}")
