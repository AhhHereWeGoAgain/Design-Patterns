from abc import ABC, abstractmethod


class AbstractSubject(ABC):
    """
    Абстрактный класс субъекта, за которым можно наблюдать.
    Определяет методы для управления наблюдателями:
    - add_observer - добавить наблюдателя
    - remove_observer - удалить наблюдателя
    - notify_observers - уведомить всех наблюдателей
    """

    def __init__(self):
        self._observers = []  # Защищенный атрибут вместо приватного

    def add_observer(self, observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def remove_observer(self, observer):
        if observer in self._observers:
            self._observers.remove(observer)

    def notify_observers(self, message):
        for observer in self._observers:
            observer.update(message)


class AbstractObserver(ABC):
    """
    Абстрактный класс наблюдателя.
    Конкретные наблюдатели должны реализовать метод update.
    """

    @abstractmethod
    def update(self, message: str):
        pass


class Logger(AbstractObserver):
    def update(self, message: str):
        print(f"Log: {message}")


class TelegramNotifier(AbstractObserver):
    def update(self, message: str):
        print(f"Telegram Alert: {message}")


class EventManager(AbstractSubject):
    """
    Конкретный субъект, который управляет событиями и уведомляет наблюдателей.
    """

    def __init__(self):
        super().__init__()

    def trigger_event(self, message: str):
        """
        Публичный метод для инициации события и уведомления наблюдателей
        """
        print(f"Event triggered: {message}")
        self.notify_observers(message)


if __name__ == "__main__":
    # Создаем менеджер событий
    event_manager = EventManager()

    # Создаем наблюдателей
    logger = Logger()
    telegram_notifier = TelegramNotifier()

    # Подписываем наблюдателей
    event_manager.add_observer(logger)
    event_manager.add_observer(telegram_notifier)

    # Имитируем события
    event_manager.trigger_event("User logged in")
    event_manager.trigger_event("Error: Database connection failed")

    # Отписываем один из наблюдателей
    event_manager.remove_observer(logger)
    event_manager.trigger_event("Warning: High memory usage")