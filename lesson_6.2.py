class Animal:
    def move(self):
        print('животное двигается')

class Flying(Animal):
    def move(self):
        print('умею летать')

class Swimming(Animal):
    def move(self):
        print('умею плавать')

class Duck(Swimming, Flying):
    def move(self):
        print('утка летает и плавает')
        super().move()


donald = Duck()
donald.move()
# MRO - method resolution order - порядок поиска метода
print(Duck.__mro__)
print(Duck.mro())
fish = Swimming()
fish.move()
print(Swimming.mro())



