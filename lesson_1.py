class Car:
    # методы:
    # initialize - конструктор, инициализатор
    def __init__(self, marka, color):
        # свойства объекта
        self.marka = marka
        self.color = color

    def drive_to(self, destination):
        print(f'Машина марки {self.marka} едет в сторону {destination}')


car1 = Car('BMW', 'black')
car2 = Car('Audi', 'silver')
print(car1, car2)
print(f'Car 1: {car1.color}, {car1.marka}')
print(f'Car 2: {car2.color}, {car2.marka}')
print(type(car1))
print(type('car'), type([1, 2, 3]))
car2.drive_to('Токмок')
car1.color = 'white'
print(f'Car 1: {car1.color}, {car1.marka}')
car1.change_color('black')
car2.horse_power = 100 # так делать не нужно
print(f'Car 2: {car2.horse_power}, {car2.marka}')

class GameCharacter:
    def __init__(self, name, age, gender, inventory):
        self.name = name
        self.age = age
        self.gender = gender
        self.inventory = inventory

    def smth(self):
        pass
character1 = GameCharacter('Lorry', '23', 'female', 'knife')
print(f'Character1: {character1.name}, {character1.age}, {character1.gender}, {character1.inventory}')



# создать класс для персонажа игры и 1-2 объекта на его основе
# добавить метод attack в котором у героя уменьшается энергия