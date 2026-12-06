import os, sys

class color:
    def reset():
        return "\033[0m"

    def black():
        return "\033[30m"

    def red():
        return "\033[31m"

    def green():
        return "\033[32m"

    def blue():
        return "\033[34m"

    def cyan():
        return "\033[36m"

    def white():
        return "\033[37m"

def center(text):
    col = int(os.get_terminal_size().columns)
    spaces = []
    needed_spaces = round((col - len(text))/2)

    for x in range(needed_spaces):
        spaces.append(" ")

    print(f"{"".join(spaces)}{text}")

def right(text, margin=0):
    col = int(os.get_terminal_size().columns)
    spaces = []
    needed_spaces = round((col - len(text)) - margin)

    for x in range(needed_spaces):
        spaces.append(" ")

    print(f"{"".join(spaces)}{text}")

def box(text,topandbottem_box_char="═",leftandright_box_char="║",topleft_box_char="╔",topright_box_char="╗",bottemleft_box_char="╚",bottemright_box_char="╝"):
    print(topleft_box_char, end="")
    print(f"{topandbottem_box_char}" * len(text),end="")
    print(topright_box_char)

    print(f"{leftandright_box_char}{text}{leftandright_box_char}")

    print(bottemleft_box_char, end="")
    print(f"{topandbottem_box_char}" * len(text),end="")
    print(bottemright_box_char)

def div(length, div_char="+", div_char2="-"):
    chars = [div_char, div_char2]

    for l in range(int(length / 2)):
        print("".join(chars),end="")

def noend(text):
    print(text,end="")

def backspace():
    print("\r\033[F\033[K", end="")

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

class cursor:
    def hide():
        sys.stdout.write('\033[?25l')
        sys.stdout.flush()

    def show():
        sys.stdout.write('\033[?25h') 
        sys.stdout.flush()
