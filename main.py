from commands.commands import Menu, ExitProgram
from commands.file_commands import ShowSavesMenu
from commands.array_commands import ShowArrayMenu
from file_management.files import SavesManager
from helpers import clear_console

def main():
    clear_console()

    object = {
        "manager": SavesManager(),
        "matrices": []
    }

    menu = Menu([
        ExitProgram("Exit"),
        ShowSavesMenu("Manage save files", object),
        ShowArrayMenu("Manage your matrices", object)
    ])

    while True:
        menu.print()
        i = int(input("Choose command: "))
        clear_console()
        menu.execute(i)

main()





