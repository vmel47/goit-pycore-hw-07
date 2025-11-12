from functools import wraps
from utils import normalize_phone, is_valid_args_count
from addressbook import AddressBook, Record
from exceptions import PhoneNumberFormatError, NoSuchContactError
from birthdays_provider import get_upcoming_birthdays


def input_error(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except NoSuchContactError as e:
            name = e.args[0] if e.args else None
            if name:
                return f"There is no contact with the name {name}."
            else:
                return "Contact not found."
        except PhoneNumberFormatError as e:
            return str(e)
        except (ValueError, IndexError) as e:
            return str(e) or "Invalid format."

    return inner


@input_error
def add_contact(args, book: AddressBook):
    if not is_valid_args_count(args, 2):
        raise IndexError(
            "Invalid format. Expected name and phone as arguments"
        )

    name, phone, *_ = args
    phone = normalize_phone(phone)
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change(args, book: AddressBook):
    if not is_valid_args_count(args, 3):
        raise IndexError(
            "Invalid format. Expected name, old phone, "
            "and new phone as arguments"
        )

    name, old_phone, new_phone, *_ = args
    record = book.find(name)

    if record is None:
        raise NoSuchContactError(name)

    old_phone = normalize_phone(old_phone)
    new_phone = normalize_phone(new_phone)
    record.edit_phone(old_phone, new_phone)
    return "Contact changed."


@input_error
def show_phone(args, book: AddressBook):
    if not is_valid_args_count(args, 1):
        raise IndexError("Invalid format. Expected name as argument")

    name = args[0]
    record = book.find(name)

    if record is None:
        raise NoSuchContactError(name)

    return "\n".join(p.value for p in record.phones)


@input_error
def show_all(book: AddressBook):

    if len(book.data) == 0:
        raise ValueError("There are no contacts to show.")

    return "\n".join(str(record) for record in book.data.values())


@input_error
def add_birthday(args, book: AddressBook):
    if not is_valid_args_count(args, 2):
        raise IndexError("Invalid format. Expected name and date as arguments")

    name, date, *_ = args
    record = book.find(name)

    if record is None:
        raise NoSuchContactError(name)

    record.add_birthday(date)
    message = f"Birthday added to {name} contact."
    return message


@input_error
def show_birthday(args, book):
    if not is_valid_args_count(args, 1):
        raise IndexError("Invalid format. Expected name as argument")

    if len(book.data) == 0:
        raise ValueError("There are no contacts to show.")

    name = args[0]
    record = book.find(name)

    if record is None:
        raise NoSuchContactError(name)

    if record.birthday is None:
        raise ValueError(f"There are no birthday data for contact {name}")

    return record.birthday.formatted()


@input_error
def birthdays(book: AddressBook):
    upcoming_birthdays = get_upcoming_birthdays(book)

    if not upcoming_birthdays:
        return "There are no birthdays next week."

    return "\n".join(
        f"{b['name']}: {b['congratulation_date']}"
        for b in upcoming_birthdays
    )
