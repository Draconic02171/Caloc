import os
import platform

import printree
from colorama import Back, Fore, Style, init

init()
os_name = platform.system()


def message(msg):
    print(
        Back.WHITE
        + Fore.WHITE
        + Style.BRIGHT
        + "MSG :"
        + Style.RESET_ALL
        + Fore.WHITE
        + msg
        + Style.RESET_ALL
    )


def debugger(msg, List):
    print(
        Back.GREEN
        + Fore.WHITE
        + Style.BRIGHT
        + "DEBUG :"
        + Style.RESET_ALL
        + Fore.GREEN
        + msg
        + Style.RESET_ALL
        + Fore.CYAN
    )
    printree.ptree(List)
    print(Style.RESET_ALL)


def error(msg):
    print(
        Back.RED
        + Fore.WHITE
        + Style.BRIGHT
        + "Err :"
        + Style.RESET_ALL
        + Fore.RED
        + msg
        + Style.RESET_ALL
    )


def clearScreen():
    if os_name == "Windows":
        os.system("CLS")
    elif os_name == "Linux":
        os.system("clear")
    elif os_name == "Darwin":
        os.system("clear")
    else:
        error("cannot perform the 'ClearScreen': Unkown OS")


def about():
    print(
        ""
        + Fore.CYAN
        + "   ░██████             ░██                       \n"
        + "  ░██   ░██            ░██                       \n"
        + " ░██         ░██████   ░██  ░███████   ░███████  \n"
        + " ░██              ░██  ░██ ░██    ░██ ░██    ░██ \n"
        + " ░██         ░███████  ░██ ░██    ░██ ░██        \n"
        + "  ░██   ░██ ░██   ░██  ░██ ░██    ░██ ░██    ░██ \n"
        + "   ░██████   ░█████░██ ░██  ░███████   ░███████  \n"
    )
    print(
        "\n"
        + Style.BRIGHT
        + "| Caloc |"
        + "\n"
        + "a calculator, made for studying interpreter"
        + Style.RESET_ALL
        + "\nCreated by "
        + Style.BRIGHT
        + "Draconic"
        + Style.NORMAL
    )
