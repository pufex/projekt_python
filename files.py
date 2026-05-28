import os
import re
import numpy as np

class SavesManager:
    _file_prefix = "matrices_"
    _ext = ".txt"

    @staticmethod
    def _check_if_its_save_file(el):
        pattern = f"^{SavesManager._file_prefix}\\d+\\{SavesManager._ext}$"
        return re.match(pattern, el)

    def __init__(self, path=None):
        if path is None:
            path = os.getcwd()
        elif not os.path.exists(path):
            raise ValueError

        i = 0
        for el in os.listdir(path):
            if SavesManager._check_if_its_save_file(el):
                i = i + 1

        self._path = path
        self._saves_number = i

    @property
    def path(self):
        return self._path

    @property
    def n(self):
        return self._saves_number

    def load_saved_file(self, i):
        if i <= 0 or i > self._saves_number:
            raise IndexError

        matrices = []
        save_path = os.path.join(self._path, SavesManager._file_prefix + str(i) + SavesManager._ext)
        with open(save_path, "r") as file:
            line = file.readline()
            while line != "":
                w = int(line.removesuffix("\n"))
                l = []
                for i in range(w):
                    l.append([float(i) for i in file.readline().split()])
                matrices.append(np.array(l))
                line = file.readline()
        return matrices

    def save_to_file(self, i, matrices):
        if i <= 0 or i > self._saves_number:
            raise IndexError

        save_path = os.path.join(self._path, SavesManager._file_prefix + str(i) + SavesManager._ext)
        with open(save_path, "w") as file:
            for matrix in matrices:
                w = matrix.shape[0]
                file.write(f'{w}\n')
                for row in matrix:
                    numbers = [str(i) for i in row]
                    file.write(" ".join(numbers) + "\n")

    def switch_files(self, i, j):
        if i <= 0 or i > self._saves_number or j <= 0 or j > self._saves_number:
            raise IndexError
        elif i != j:
            prefix = SavesManager._file_prefix
            extension = SavesManager._ext
            temp = os.path.join(self.path, "temp.txt")
            i_path = os.path.join(self.path, prefix + str(i) + extension)
            j_path = os.path.join(self.path, prefix + str(j) + extension)
            os.rename(i_path, temp)
            os.rename(j_path, i_path)
            os.rename(temp, j_path)


    def append_save(self):
        prefix = SavesManager._file_prefix
        ext = SavesManager._ext
        new_save_path = os.path.join(self._path, prefix + str(self._saves_number + 1) + ext)
        open(new_save_path, "w").close()
        self._saves_number = self._saves_number + 1

    def print(self):
        for i in range(self._saves_number):
            print(f"Save {i + 1}")


