import numpy as np
from typing import Optional


class Matrix:
    def __init__(self):
        self.data = {}
    
    def create(self, name, rows, cols):
        print(f"\nEnter matrix '{name}' ({rows}x{cols}):")
        try:
            matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    val = float(input(f"[{i}][{j}]: "))
                    row.append(val)
                matrix.append(row)
            self.data[name] = np.array(matrix)
            print(f"✓ '{name}' created\n")
            return True
        except ValueError:
            print("✗ Invalid input\n")
            return False
    
    def load(self, name, array):
        self.data[name] = np.array(array, dtype=float)
    
    def get(self, name):
        if name in self.data:
            return self.data[name]
        print(f"✗ '{name}' not found\n")
        return None
    
    def show(self, name):
        m = self.get(name)
        if m is not None:
            print(f"\n{name}:")
            print(m)
            print()
    
    def list_all(self):
        if not self.data:
            print("✗ No matrices\n")
            return
        print("\n" + "="*40)
        for name in self.data:
            self.show(name)
    
    def add(self, m1, m2, out):
        a = self.get(m1)
        b = self.get(m2)
        if a is None or b is None:
            return
        if a.shape != b.shape:
            print("✗ Shapes don't match\n")
            return
        self.data[out] = a + b
        print(f"✓ Stored in '{out}'\n")
    
    def sub(self, m1, m2, out):
        a = self.get(m1)
        b = self.get(m2)
        if a is None or b is None:
            return
        if a.shape != b.shape:
            print("✗ Shapes don't match\n")
            return
        self.data[out] = a - b
        print(f"✓ Stored in '{out}'\n")
    
    def mul(self, m1, m2, out):
        a = self.get(m1)
        b = self.get(m2)
        if a is None or b is None:
            return
        if a.shape[1] != b.shape[0]:
            print(f"✗ Can't multiply: {a.shape} × {b.shape}\n")
            return
        self.data[out] = np.dot(a, b)
        print(f"✓ Stored in '{out}'\n")
    
    def transpose(self, name, out):
        m = self.get(name)
        if m is not None:
            self.data[out] = m.T
            print(f"✓ Stored in '{out}'\n")
    
    def det(self, name):
        m = self.get(name)
        if m is None:
            return
        if m.shape[0] != m.shape[1]:
            print("✗ Must be square\n")
            return
        det_val = np.linalg.det(m)
        print(f"✓ Determinant: {det_val:.4f}\n")
    
    def inv(self, name, out):
        m = self.get(name)
        if m is None:
            return
        if m.shape[0] != m.shape[1]:
            print("✗ Must be square\n")
            return
        try:
            self.data[out] = np.linalg.inv(m)
            print(f"✓ Stored in '{out}'\n")
        except np.linalg.LinAlgError:
            print("✗ Singular matrix\n")
    
    def scale(self, name, scalar, out):
        m = self.get(name)
        if m is not None:
            self.data[out] = m * scalar
            print(f"✓ Stored in '{out}'\n")


def menu():
    matrix = Matrix()
    
    while True:
        print("="*40)
        print("1. Create   2. Load demo   3. Show")
        print("4. Add      5. Subtract    6. Multiply")
        print("7. Transpose  8. Determinant  9. Inverse")
        print("10. Scale   11. List all   0. Exit")
        print("="*40)
        
        choice = input("Choice: ").strip()
        
        if choice == "0":
            print("✓ Exit\n")
            break
        elif choice == "1":
            name = input("Name: ")
            try:
                rows = int(input("Rows: "))
                cols = int(input("Cols: "))
                matrix.create(name, rows, cols)
            except ValueError:
                print("✗ Invalid\n")
        elif choice == "2":
            matrix.load("A", [[1, 2], [3, 4]])
            matrix.load("B", [[5, 6], [7, 8]])
            matrix.load("C", [[2, 0], [0, 2]])
            print("✓ Loaded A, B, C\n")
        elif choice == "3":
            name = input("Name: ")
            matrix.show(name)
        elif choice == "4":
            m1 = input("Matrix 1: ")
            m2 = input("Matrix 2: ")
            out = input("Output: ")
            matrix.add(m1, m2, out)
        elif choice == "5":
            m1 = input("Matrix 1: ")
            m2 = input("Matrix 2: ")
            out = input("Output: ")
            matrix.sub(m1, m2, out)
        elif choice == "6":
            m1 = input("Matrix 1: ")
            m2 = input("Matrix 2: ")
            out = input("Output: ")
            matrix.mul(m1, m2, out)
        elif choice == "7":
            name = input("Name: ")
            out = input("Output: ")
            matrix.transpose(name, out)
        elif choice == "8":
            name = input("Name: ")
            matrix.det(name)
        elif choice == "9":
            name = input("Name: ")
            out = input("Output: ")
            matrix.inv(name, out)
        elif choice == "10":
            name = input("Name: ")
            try:
                scalar = float(input("Scalar: "))
                out = input("Output: ")
                matrix.scale(name, scalar, out)
            except ValueError:
                print("✗ Invalid\n")
        elif choice == "11":
            matrix.list_all()
        else:
            print("✗ Invalid\n")


if __name__ == "__main__":
    menu()
