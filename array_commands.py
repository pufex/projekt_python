from commands.commands import Command, ObjectCommand, Menu
from helpers import clear_console
import numpy as np

class ShowArrayMenu(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        menu = Menu([
            Command("Go back"),
            PrintArray("Print array", self.object),
            AppendMatrix("Add new matrix", self.object),
            FillArray("Fill array", self.object),
            SwitchMatrices("Switch two matrices in array.", self.object),
            RemoveMatrix("Remove a matrix from array", self.object)
        ])
        i = None
        while i is None or i != 0:
            if len(self.object["matrices"]) == 0:
                print("Matrices: []")
            else:
                print(f"Number of matrices: {len(self.object["matrices"])}")
            menu.print()
            i = int(input("Your choice: "))
            clear_console()
            menu.execute(i)

class AppendMatrix(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        w = int(input("Enter number of rows: "))
        k = int(input("Enter number of columns: "))
        v = float(input("Enter elements' initial value: "))
        if w < 0 or k < 0:
            print("Invalid sizes of arrays")
        else:
            self.object["matrices"].append(np.full((w,k), v))
            print(f"Matrix {w}x{k} created!")

class FillArray(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        i = int(input("Give a natural number greater than 3: "))
        if i > 3:
            self.object["matrices"].clear()
            for i in range(i, i + 6):
                self.object["matrices"].append(np.zeros((i, i)))
        else:
            print("You didn't give a number that's greater than 3.")

class SwitchMatrices(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        n = len(self.object["matrices"])
        self._show_matrices_numbers()
        i = int(input("Pick first matrix: "))
        j = int(input("Pick seconds matrix: "))
        if i < 0 or j < 0 or i >= n or j >= n:
            print("Invalid index/es.")
        elif i != j:
            mtxs = self.object["matrices"]
            mtxs[i], mtxs[j] = mtxs[j], mtxs[i]

class RemoveMatrix(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        self._show_matrices_numbers()
        i = int(input("Enter the number of matrix that you wish to remove: "))
        if i < 0 or i >= len(self.object["matrices"]):
            print("Invalid index.")
        else:
            self.object["matrices"].pop(i)

class PrintArray(ObjectCommand):
    def __init__(self, name, object):
        super().__init__(name, object)

    def execute(self):
        for mtx in self.object["matrices"]:
            print(mtx)