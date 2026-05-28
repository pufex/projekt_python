from commands.commands import Command, Menu, ObjectCommand
from helpers import clear_console

class ShowSavesMenu(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        menu = Menu([
            Command("Go back"),
            SaveArray("Save array", self.object),
            LoadArray("Load array", self.object),
            AppendSaves("Add new save file", self.object),
            SwitchSaves("Switch two saves' contents", self.object)
        ])
        i = None
        while i is None or i != 0:
            menu.print()
            i = int(input("Your choice: "))
            clear_console()
            menu.execute(i)

class SaveArray(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        self.object["manager"].print()
        i = int(input("Give the number of the file: "))
        try:
            self.object["manager"].save_to_file(i, self.object["matrices"])
        except IndexError:
            print("Invalid file number.")
        # except Exception:
        #     print("Something went wrong. ")

class LoadArray(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        self.object["manager"].print()
        i = int(input("Give the number of the file: "))
        try:
            matrices = self.object["manager"].load_saved_file(i)
            self.object["matrices"].clear()
            self.object["matrices"] = matrices
            print("")
        except IndexError:
            print("Invalid file number.")
        #except Exception:
           # print("Failed to load array.")

class AppendSaves(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        self.object["manager"].append_save()
        print(f"New saves number: {self.object["manager"].n}")

class SwitchSaves(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        self.object["manager"].print()
        i = int(input("Enter first file's number: "))
        j = int(input("Enter second file's number: "))
        try:
            self.object["manager"].switch_files(i, j)
        except IndexError:
            print("Invalid file number/s.")
        except Exception:
            print("Couldn't finish this operation.")
