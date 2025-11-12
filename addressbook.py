from collections import UserDict
from exceptions import PhoneNumberFormatError, NoSuchContactError
from utils import parse_birthday_date


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        self.edit_number(value)

    def edit_number(self, value):
        if not self.is_valid_number(value):
            raise PhoneNumberFormatError()
        self.value = value

    def is_valid_number(self, value):
        return len(value) == 10 and value.isdigit()


class Birthday(Field):
    def __init__(self, value):
        try:
            self.value = parse_birthday_date(value)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

    def formatted(self):
        return self.value.strftime("%d.%m.%Y")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number):
        self.phones = [p for p in self.phones if p.value != phone_number]

    def edit_phone(self, old_number, new_number):
        phone = self.find_phone(old_number)
        if phone is None:
            raise ValueError(f"Phone number {old_number} not found.")
        phone.edit_number(new_number)

    def find_phone(self, phone_number):
        return next((p for p in self.phones if p.value == phone_number), None)

    def add_birthday(self, birthday_date):
        self.birthday = Birthday(birthday_date)

    def __str__(self):
        phones = ", ".join(p.value for p in self.phones)
        if self.birthday:
            return (
                f"Contact name: {self.name.value}, phones: {phones}, "
                f"birthday: {self.birthday.formatted()}"
            )
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, value) -> 'Record | None':
        if value in self.data:
            return self.data[value]

    def delete(self, value):
        record = self.find(value)
        if record is None:
            raise NoSuchContactError(f"No such contact with name: {value}")
        self.data.pop(value)
