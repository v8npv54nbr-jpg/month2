class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if self.higher_education == True:
            print(f'меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, высшее образование есть')
        else:
            print(f'меня зовут {self.name}, я родился {self.birth_date}, по профессии {self.occupation}, высшего образования нет')


class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        if self.higher_education == True:
            print(f'меня зовут {self.name}, я одноклассник Милы из группы {self.group_name}, я родился {self.birth_date}, по профессии {self.occupation}, высшее образование есть')
        else:
            print(f'меня зовут {self.name}, я одноклассник Милы из группы {self.group_name}, я родился {self.birth_date}, по профессии {self.occupation}, высшего образования нет')
            
class Friend(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        if self.higher_education == True:
            print(f'меня зовут {self.name}, я подруга Макса, я родилась {self.birth_date}, по профессии {self.occupation}, высшее образование есть, моё хобби {self.hobby}')
        else:
            print(f'меня зовут {self.name}, я подруга Макса, я родилась {self.birth_date}, по профессии {self.occupation}, высшего образования нет, моё хобби {self.hobby}')

classmate1 = Classmate('Дэни', '09.08.2005', 'продавец', True, 'd-105')
classmate2 = Classmate('Джон', '03.12.2000', 'кондитер', True, 'd-105' )
friend1 = Friend('Клара', '02.10.2000', 'дизайнер', True, 'лепка из глины')
friend2 = Friend('Джессика', '23.09.2006', 'бариста', False, 'вязание')
classmate1.introduce()
classmate2.introduce()
friend1.introduce()
friend2.introduce()
