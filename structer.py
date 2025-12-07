from utills import *

MAXITERATIONS = 500


def BuildAST(PostFix):
    if PostFix == None:
        error("No PostFix passed <func : PostFix> ")
        return None

    AST = []
    Node = {"type": "BinaryExpr", "operator": None, "left": None, "right": None}

    for index in range(len(PostFix)):
        if PostFix[index]["type"] == "number":
            AST.append(PostFix[index])
        elif PostFix[index]["type"] == "operator":
            BinaryExpr = Node.copy()
            BinaryExpr["operator"] = PostFix[index]["symbol"]

            # =============Right Side=============
            if len(AST) > 0:
                if (
                    AST[len(AST) - 1]["type"] == "number"
                    or AST[len(AST) - 1]["type"] == "BinaryExpr"
                ):
                    BinaryExpr["right"] = AST.pop(len(AST) - 1)
            else:
                error("run out of item in stack")
                debugger("STACK", AST)
                return None

            # =============Left Side=============
            if len(AST) > 0:
                if (
                    AST[len(AST) - 1]["type"] == "number"
                    or AST[len(AST) - 1]["type"] == "BinaryExpr"
                ):
                    BinaryExpr["left"] = AST.pop(len(AST) - 1)
            else:
                error("run out of item in stack")
                debugger("STACK", AST)
                return None

            AST.append(BinaryExpr)

    return AST


def ToPostFix(BakedToken):
    if BakedToken == None:
        error("No BakedToken passed <func : BakedToken> ")
        return None

    Operand = []
    Out = []

    while len(BakedToken) > 0:
        if BakedToken[0]["type"] == "operator":
            if len(Operand) == 0:
                Operand.append(BakedToken.pop(0))
                continue

            for i in range(len(Operand)):
                if Operand[i]["value"] > BakedToken[0]["value"]:
                    Out.append(Operand.pop(i))
                Operand.append(BakedToken.pop(0))
                break

        elif BakedToken[0]["type"] == "number":
            Out.append(BakedToken.pop(0))
        else:
            error(f"unkown BakedToken type {BakedToken[0]}")

    while len(Operand) > 0:
        Out.append(Operand.pop(len(Operand) - 1))

    return Out
