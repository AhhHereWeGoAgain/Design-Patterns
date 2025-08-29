# Декоратор для логирования
def log_method(func):
    def wrapper(*args, **kwargs):
        print(f"Вызван метод {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class Dog:
    @log_method  # Декорирование вместо субклассирования
    def bark(self):
        print("Гав!")

dog = Dog()
dog.bark()