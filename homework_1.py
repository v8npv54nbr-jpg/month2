class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education == True:
            print( f'меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, высшее образование есть')
        else:
            print(f'меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, высшего образования нет')

person1 = Person('Питер', '28.05.1998', 'повар', False  )
person2 = Person('Макс', '07.03.2005', 'администратор', True)
person3 = Person('Джон', '23.08.1976', 'архитектор', True)
person1.introduce()
person2.introduce()
person3.introduce()
print(f'Person1: {person1.name}, {person1.birth_date}, {person1.occupation}, {person1.higher_education} ')
print(f'person2: {person2.name}, {person2.birth_date}, {person2.occupation}, {person2.higher_education}')
print(f'person3: {person3.name}, {person3.birth_date}, {person3.occupation}, {person3.higher_education}')
