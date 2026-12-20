class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @staticmethod
    def validate_phone_number(phone_number):
        return len(phone_number) == 10 and phone_number.isdigit()


class ContactList:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        print(Contact.validate_phone_number(phone_number))
        if Contact.validate_phone_number(phone_number):
            new_contact = Contact(name, phone_number)
            cls.all_contacts.append(new_contact)
        else:
            raise ValueError('Количество цифр некорректно')

print(ContactList.all_contacts)

ContactList.add_contact('Вася Пупкин', '2322518800')
ContactList.add_contact('Виктор Цой', '4394847400')

for contact in ContactList.all_contacts:
    print(contact.name, contact.phone_number)

ContactList.add_contact('John Doe', '43489449')