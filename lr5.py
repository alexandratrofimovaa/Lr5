import re
import os
import csv

with open("task1-en.txt", 'r', encoding='utf-8') as file:
    line = file.read()
match = re.findall(r'\b[A-Za-z]+-[A-Za-z]+\b', line)
match_1_2 = re.findall(r'\((.*?)\)', line, re.DOTALL)

with open ("task2.txt", 'r', encoding='utf-8') as file:
    line_2 = file.read()
match_2 = re.findall(r'(?:https?://)?(?:[A-Za-z0-9-]+\.)*[A-Za-z0-9-]+\.com\b(?:[/?#][^\s]*)?', line_2)

print('Задание 1. Ответ 1:', match, '\n')
print('Задание 1. Ответ 2:', match_1_2, '\n')
print('Задание 2. Ответ:', match_2, '\n')

with open("task3.txt", "r", encoding="utf-8") as file:
    line_3 = file.read()

ids = re.findall(r"(?<!\S)\d+(?!\S)", line_3)
surnames = re.findall(r"\b[A-Z][a-z]+\b", line_3)
emails = re.findall(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", line_3)
dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", line_3)
sites = re.findall(r"https?://[A-Za-z0-9.-]+\.[A-Za-z]{2,}/?", line_3)

if (len(ids) == len(surnames) == len(emails) == len(dates) == len(sites)):
    with open("task3.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Фамилия", "Электронная почта", "Дата регистрации", "Сайт"])
        writer.writerows(zip(ids, surnames, emails, dates, sites))
        print("Файл task3.csv успешно создан")

else:
    print("Количество найденных значений разных типов не совпадает")


