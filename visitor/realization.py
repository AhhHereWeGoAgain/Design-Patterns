from typing import Callable

class VisitableList(list):
    def accept(self, visitor: 'Printer'):
        visitor.visit_list(self)

class VisitableDict(dict):
    def accept(self, visitor: 'Printer'):
        visitor.visit_dict(self)

class Printer:
    def visit_list(self, visited: VisitableList):
        print(f"Visiting list: {visited}")

    def visit_dict(self, visited: VisitableDict):
        print(f"Visiting dict: {visited}")

if __name__ == '__main__':
    visitable_list = VisitableList([1, 2, 5])
    visitable_list.accept(Printer())  # Вывод: Visiting list: [1, 2, 5]

    visitable_dict = VisitableDict({'one': 1, 'two': 2, 'three': 3})
    visitable_dict.accept(Printer())  # Вывод: Visiting dict: {'one': 1, 'two': 2, 'three': 3}




