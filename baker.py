from utills import *


def BakeTokens(source):
    BakedToken = []
    numberBuffer = ""

    symbol = {"+": 1, "-": 1, "*": 2, "/": 2, "%": 2, "(": 3, ")": 3}

    for i in range(len(source)):
        if source[i].isdigit():
            numberBuffer += source[i]
            if i + 1 == len(source):
                BakedToken.append({"type": "number", "value": float(numberBuffer)})
                numberBuffer = ""

        elif (
            source[i] == "+"
            or source[i] == "-"
            or source[i] == "*"
            or source[i] == "/"
            or source[i] == "%"
        ):
            if len(numberBuffer) > 0:
                BakedToken.append({"type": "number", "value": float(numberBuffer)})
                numberBuffer = ""

            BakedToken.append(
                {
                    "type": "operator",
                    "value": int(symbol[source[i]]),
                    "symbol": source[i],
                }
            )

        else:
            if len(numberBuffer) > 0:
                BakedToken.append({"type": "number", "value": float(numberBuffer)})
                numberBuffer = ""

    return BakedToken
