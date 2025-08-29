@abstractmethod - декоратор метода класса, который будет обязхательно переопределен в наследника. 
Метод принимает self

```python
from abc import ABC, abstractmethod

class Animal(ABC):  # ABC = Abstract Base Class
  
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Гав!"

class Cat(Animal):
    pass

dog = Dog()
print(dog.make_sound())  # Гав!

cat = Cat() # TypeError: Can't instantiate abstract class Cat without an implementation for abstract method 'make_sound'

```

@staticmethod - декоратор определяющий статический метод, по сути просто функция, которая логически принадлежит классу,
полезен в случае когда мы логически разделяем структуру на service, repository и тп.

```python
class MathOperations:
    @staticmethod
    def add(a, b):
        return a + b

# Вызываем без создания объекта
print(MathOperations.add(2, 3))  # 5
```

@classmethod - декоратор определяющий метод класса, принимает первым аргументом сls. Полезен фабричным методам (альтернативных конструкторов),
методам, которые работают с классом, а не с объектом. 

```python
class Person:
    def __init__(self, name):
        self.name = name

    @classmethod
    def from_json(cls, json_data):
        return cls(json_data["name"])

# Создаём объект через classmethod
person = Person.from_json({"name": "Алиса"})
print(person.name)
```

@property - определяет геттер-метод, приниримает self. <br>
@<property>.setter - определяет setter-метод, принимает self, value.<br>

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius  # Приватное поле

    @property
    def radius(self):
        print("Достаём радиус")
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Радиус не может быть отрицательным")
        print("Устанавливаем радиус")
        self._radius = value

circle = Circle(5)
print(circle.radius)  # Достаём радиус → 5
circle.radius = 10    # Устанавливаем радиус
```

Также в конструкции языка присуствуют такие мощные инструменты для произвольного количества пизиционых аргументов - *arg, **kwargs.

Что они вообще реализуют:<br>

*arg : Позволяет функции принимать любое количество позиционных аргументов, упаковывая их в кортеж (tuple).


```python

def sum_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sum_numbers(1, 2, 3))  # 6
print(sum_numbers(10, 20))    # 30

```

**kwargs : Принимает любое количество именованных аргументов (например, name="Alice"), упаковывая их в словарь (dict).<br>
```python
def print_user_data(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_user_data(name="Alice", age=25, city="New York")
```

Также есть конструкция super(), которая позволяет вызывать методы родительского класса,
при множественном наследовании python реализует алгоритм линеаризации C3.
Порядок определения методов следующий: сначала Python ищет метод в подклассе,
затем в первом классе в списке наследования, затем во втором классе и так далее.
Если метод не найден ни в одном из классов, вызывается метод из базового класса object.
Если есть сомнения, порядок можно вывести с помощью метода cls.__mro__ (MRO - Method Resolution Order), который выведет порядок наследования

```python
class A:
    def method(self):
        print("A")

class B(A):
    def method(self):
        print("B")

class C(A):
    def method(self):
        print("C")

class D(B, C):
    pass

d = D()
d.method()  # Выведет "B" - первый родитель имеет приоритет

print(D.__mro__)
# Выведет: (<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
```


  

  