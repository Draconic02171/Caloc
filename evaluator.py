from utills import *


def Solve(sourceAST):
    if sourceAST["operator"] == "+":
        return Evaluate(sourceAST["left"]) + Evaluate(sourceAST["right"])
    elif sourceAST["operator"] == "-":
        return Evaluate(sourceAST["left"]) - Evaluate(sourceAST["right"])
    elif sourceAST["operator"] == "*":
        return Evaluate(sourceAST["left"]) * Evaluate(sourceAST["right"])
    elif sourceAST["operator"] == "/":
        return Evaluate(sourceAST["left"]) / Evaluate(sourceAST["right"])
    elif sourceAST["operator"] == "%":
        return Evaluate(sourceAST["left"]) % Evaluate(sourceAST["right"])
    else:
        error(f"unknown operand : {sourceAST}")
        return None


def Evaluate(sourceAST):
    if sourceAST["type"] == "number":
        return int(sourceAST["value"])
    elif sourceAST["type"] == "BinaryExpr":
        return Solve(sourceAST)
    else:
        error(f"unknown datatype : {sourceAST}")
        return None
