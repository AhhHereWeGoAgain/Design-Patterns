# Базовая реализация

# class SingletonClass():
#     _instance = None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super(SingletonClass, cls).__new__(cls)
#         return cls._instance


# Реализация через декоратор

# def singleton(cls):
#     instances = {}
#     def wrapper(*args, **kwargs):
#         if cls not in instances:
#             instances[cls] = cls(*args, **kwargs)
#         return instances[cls]
#     return wrapper


class Borg(object): # или Monastate, более Python-way способ и более плактичный, так как паттерн делает все эеземпляры класса одинаковыми
    _state = {}
    def __new__(cls, *args, **kwargs):
        ob = super().__new__(cls, *args, **kwargs)
        ob.__dict__ = cls._state
        return ob

