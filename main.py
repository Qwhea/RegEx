import re
from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)


# TODO 1: выполните пункты 1-3 ДЗ

unique_contacts = {}

for contact in contacts_list[1:]:
    full_name = " ".join(contact[:3]).strip().split(" ")
    
    for i in range(len(full_name)):
        if i < 3:
            contact[i] = full_name[i]

    clear_phone = re.sub(r"[^0-9]", '', contact[5])

    if len(clear_phone) == 11:
        contact[5] = re.sub(r"[7|8]?(\d{3})(\d{3})(\d{2})(\d{2})", r"+7(\1)\2-\3-\4", clear_phone)
    elif len(clear_phone) == 15:
        contact[5] = re.sub(r"[7|8]?(\d{3})(\d{3})(\d{2})(\d{2})(\d{4})", r"+7(\1)\2-\3-\4 доб.\5", clear_phone)


    key = (contact[0], contact[1])
    if key not in unique_contacts:
        unique_contacts[key] = contact[:]
    else:
        existing = unique_contacts[key]
        for i, value in enumerate(contact):
            if not existing[i]:
                existing[i] = value

result = [contacts_list[0]] + list(unique_contacts.values())

pprint(result)

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(result)