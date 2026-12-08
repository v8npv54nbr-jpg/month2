TRIP_COST = 20
class TransportCard:
    def __init__(self, owner, balance=0):
        self.__owner = owner
        self.__balance = balance

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError('Сумма пополнения должна быть положительной')
        self.__balance += amount


    def pay_for_trip(self):
        if self.__balance >= TRIP_COST :
            self.__balance -= TRIP_COST
        else:
            raise ValueError('Недостаточно средств на карте')

card1 = TransportCard('Том')
card2 = TransportCard('Скай')

card1.add_money(100)
card2.add_money(40)

print(card1.get_owner(), card1.get_balance())
print(card2.get_owner(), card2.get_balance())

card1.pay_for_trip()
card2.pay_for_trip()
card2.pay_for_trip()

print(card1.get_owner(),card1.get_balance())
print(card2.get_owner(),card2.get_balance())

try:
    card2.pay_for_trip()
except ValueError as error:
    print(error)

try:
    card1.add_money(-50)
except ValueError as error:
    print(error)

try:
    card1.add_money(0)
except ValueError as error:
    print(error)



