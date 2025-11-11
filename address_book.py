from collections import UserDict
import re

class Field:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = new_value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass

class Phone(Field):
    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not re.fullmatch(r"^\d{10}$", new_value):
            raise ValueError("Номер телефону має складатися рівно з 10 цифр.")
        self._value = new_value

    def __init__(self, value):
        super().__init__(value)

class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number: str):
        try:
            phone = Phone(phone_number)
            if phone.value not in [p.value for p in self.phones]:
                self.phones.append(phone)
            else:
                print(f"Номер {phone_number} вже існує для контакту {self.name.value}.")
        except ValueError as e:
            print(f"Помилка при додаванні телефону: {e}")

    def remove_phone(self, phone_number: str):
        initial_count = len(self.phones)
        self.phones = [p for p in self.phones if p.value != phone_number]
        if len(self.phones) == initial_count:
            print(f"Номер {phone_number} не знайдено для контакту {self.name.value}.")
        else:
            print(f"Номер {phone_number} видалено для контакту {self.name.value}.")

    def edit_phone(self, old_phone: str, new_phone: str):
        found = False
        for p in self.phones:
            if p.value == old_phone:
                try:
                    p.value = new_phone
                    print(f"Телефон {old_phone} оновлено на {new_phone} для контакту {self.name.value}.")
                    found = True
                    break
                except ValueError as e:
                    print(f"Помилка при редагуванні: {e}")
                    return

        if not found:
            print(f"Номер {old_phone} не знайдено для контакту {self.name.value}.")

    def find_phone(self, phone_number: str) -> Phone | None:
        for p in self.phones:
            if p.value == phone_number:
                return p
        return None

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"

class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record
        print(f"Запис для контакту {record.name.value} додано.")

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
            print(f"Запис для контакту {name} видалено.")
        else:
            print(f"Запис з ім'ям {name} не знайдено.")