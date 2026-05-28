class Command:
    def __init__(self, name):
        self.name = name

    def execute(self):
        return None

class ObjectCommand(Command):
    def __init__(self, name, object):
        super().__init__(name)
        self.object = object

    def _show_matrices_numbers(self):
        n = len(self.object["matrices"])
        if n == 0:
            print("There is no matrices")
            pass
        elif n == 1:
            print("Only matrix number 0.")
        else:
            print(f"Matrices from 0,...,{n-1}.")

class ExitProgram(Command):
    def __init__(self, name):
        super().__init__(name)

    def execute(self):
        exit(0)

class Menu:
    def __init__(self, commands: list[Command]):
        self.commands = commands

    def print(self):
        for i in range(len(self.commands)):
            print(f"{i}. {self.commands[i].name}")

    def execute(self, i):
        self.commands[i].execute()





