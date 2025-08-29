# Внешняя библиотека (нельзя менять)
class ExternalSmsService:
    def send_sms(self, phone: str, text: str) -> bool:
        print(f"SMS to {phone}: {text}")
        return True

# Ваш код (ожидает метод `send(message: str)`)
class NotificationSystem:
    def send_notification(self, sender):
        sender.send("Hello!")  # Ожидает метод .send()

# Адаптер (наследование)
class SmsAdapter(ExternalSmsService):
    def send(self, message: str) -> bool:
        phone = "+1234567890"
        return self.send_sms(phone, message)

# Или композиция (предпочтительнее)
class SmsAdapter:
    def __init__(self, sms_service: ExternalSmsService):
        self.sms_service = sms_service

    def send(self, message: str) -> bool:
        phone = "+1234567890"
        return self.sms_service.send_sms(phone, message)

if __name__ == "__main__":
    # Старый сервис
    external_sms = ExternalSmsService()

    # Адаптер
    adapter = SmsAdapter(external_sms)

    # Ваша система
    notification_system = NotificationSystem()
    notification_system.send_notification(adapter)