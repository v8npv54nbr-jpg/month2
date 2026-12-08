# Инкапсуляция - сокрытие

class BankAcccount:
    def __init__(self, name, balance, secret_code):
        self._name = name
        self.__balance = balance
        self.__secret_code = None
        self.__secret_code = secret_code

 # геттер для баланса
    def get_balance(self):
        return self.__balance

    # геттер для секретного кода
    def get_secret_code(self):
        return self.__secret_code

    # сеттер
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            #print('Новый секретный код слишком короткий')
            raise ValueError ('Новый секретный код слишком короткий. Минимум 6 символов')
        self.__secret_code = new_secret_code

    @property
    def secret_code(self):
        return self.__secret_code

    @secret_code.setter
    def secret_code(self, new_secret_code):
        print(f'внутри сеттера {new_secret_code}')
        if len(new_secret_code) < 6:
            # print("Новый секретный код слишком короткий")
            raise ValueError ('Новый секретный код слишком короткий. Минимум 6 символов')
        self.__secret_code = new_secret_code



Kamila_account = BankAcccount("Kamila", 10_000, 'abcdef')
print(Kamila_account._name)
#Kamila_account.__balance = -1_000
# name mangling - искажение имени
Kamila_account._name = "Almaz"
print(Kamila_account.__dict__)
#print(Kamila_account._name, Kamila_account.__balance)
print(Kamila_account.get_balance())
print(Kamila_account.get_secret_code())
Kamila_account.set_secret_code('qwerty')
print(Kamila_account.get_secret_code())
print(Kamila_account.secret_code)
Kamila_account.secret_code = ('qwerty12')
print(Kamila_account.secret_code)

