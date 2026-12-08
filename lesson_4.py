from abc import ABC, abstractmethod

# абстракция

# абстрактный классс
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass


class TelegramNotification(Notification):
    def test(self):
        pass
    # реализация абстрактного метода
    def send(self, message):
        print(f'Уведомление через TG: {message}')


class EmailNotification(Notification):
    def test2(self):
        pass

    def send(self, message):
        print(f'Уведомление через e-mail: {message}')


#noti1 = Notification()
#noti1.send('Осторожно')
try:
    tg_noti1 = TelegramNotification()
    email_noti = EmailNotification()
    for nt in (tg_noti1, email_noti):
        nt.send('Привет')
except TypeError as e:
        print(e)

