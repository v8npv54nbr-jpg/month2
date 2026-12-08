class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age < 0:
            raise ValueError('Возраст не может быть отрицательным')
        self.__age = age

    def set_name(self, name):
        if not name or not name.strip():
            raise ValueError('Имя не может быть пустым')
        self.__name = name.strip()

    def make_sound(self):
        return 'Звук животного'

class Bunny(Animal):
    def make_sound(self):
        return 'пи!'

class Cat(Animal):
    def make_sound(self):
        return 'мяу!'

bunny = Bunny('Петрик', 2)
kitty = Cat('Мики', 5)

print(bunny.get_name(),bunny.make_sound())
print(kitty.get_name(),kitty.make_sound())

kitty.set_age(2)
kitty.set_name('Куки')
print(kitty.get_age())
print(kitty.get_name())