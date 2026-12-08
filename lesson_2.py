# наследование
# родительский класс, суперкласс, предок
class Car:
    def __init__(self, marka, color):
        self.marka = marka
        self.color = color

    def drive_to(self, destination):
        print(f'Машина марки {self.marka} едет в сторону {destination}')

    def change_color(self, new_color):
        self.color = new_color

# дочерние классы, потомки, подклассы
class ElectroCar(Car):
    def __init__(self, marka, color, battery = 0):
        super().__init__(marka, color)
        self.battery = battery

# переопределение
    def drive_to(self, destination):
        if self.battery > 10:
            # super().drive_to(destination)
            self.battery -= 10
            print(f'Электро-машина марки {self.marka} едет в сторону {destination}')
        else:
            print(f'Мало заряда, не могу поехать в {destination}')

     # новый метод
    def charge_battery(self):
        print('Идет заряд ...')
        self.battery = 100


class SportCar(Car):
    pass

tesla = ElectroCar('Tesla', 'blue')
print(tesla.marka, tesla.color, tesla.battery)
tesla.drive_to('Бишкек')
tesla.charge_battery()
tesla.drive_to('Бишкек')

# полиморфизм
car1 = Car('Mercedes', 'blue')
ferrari = SportCar('Ferrari', 'red')

tesla.drive_to(destination='Каракол')
tesla.drive_to(destination='Каракол')
ferrari.drive_to(destination='Каракол')

vehicles = [car1, ferrari, tesla]
for v in vehicles:
    v.drive_to('Каракол')