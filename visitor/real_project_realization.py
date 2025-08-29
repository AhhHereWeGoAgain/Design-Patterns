from abc import ABC, abstractmethod
from typing import List

class Employee(ABC):
    """Абстрактный сотрудник."""
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    @abstractmethod
    def accept(self, visitor):
        pass


class Developer(Employee):
    """Разработчик."""
    def __init__(self, name: str, salary: float, language: str):
        super().__init__(name, salary)
        self.language = language

    def accept(self, visitor):
        visitor.visit_developer(self)

class Manager(Employee):
    """Менеджер с подчинёнными."""
    def __init__(self, name: str, salary: float, subordinates: List[Employee]):
        super().__init__(name, salary)
        self.subordinates = subordinates

    def accept(self, visitor):
        visitor.visit_manager(self)

class Department:
    """Департамент с сотрудниками."""
    def __init__(self, name: str, employees: List[Employee]):
        self.name = name
        self.employees = employees

    def accept(self, visitor):
        visitor.visit_department(self)


class SalaryCalculator:
    """Считает общие затраты на зарплаты."""
    def __init__(self):
        self.total_salary = 0.0

    def visit_developer(self, developer: Developer):
        self.total_salary += developer.salary

    def visit_manager(self, manager: Manager):
        self.total_salary += manager.salary
        for subordinate in manager.subordinates:
            subordinate.accept(self)

    def visit_department(self, department: Department):
        for employee in department.employees:
            employee.accept(self)

class ReportGenerator:
    """Генерирует текстовый отчёт."""
    def __init__(self):
        self.report = []

    def visit_developer(self, developer: Developer):
        self.report.append(f"Разработчик: {developer.name}, Язык: {developer.language}")

    def visit_manager(self, manager: Manager):
        self.report.append(f"Менеджер: {manager.name}, Подчинённых: {len(manager.subordinates)}")
        for subordinate in manager.subordinates:
            subordinate.accept(self)

    def visit_department(self, department: Department):
        self.report.append(f"Департамент: {department.name}")
        for employee in department.employees:
            employee.accept(self)


if __name__ == "__main__":
    # Создаём структуру компании
    dev1 = Developer("Ваня", 100000, "Python")
    dev2 = Developer("Саня", 90000, "Java")
    manager = Manager("Даня", 150000, [dev1, dev2])
    dept = Department("IT", [manager, Developer("Дейв", 95000, "C++")])

    # Visitor 1: Расчёт зарплат
    calculator = SalaryCalculator()
    dept.accept(calculator)
    print(f"Общие затраты: {calculator.total_salary} руб.")  # 435000 руб.

    # Visitor 2: Отчёт
    report = ReportGenerator()
    dept.accept(report)
    print("\n".join(report.report))