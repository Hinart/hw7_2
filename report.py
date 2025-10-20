import sys
import csv
import calendar
import os
from datetime import datetime
sys.path.append(os.path.dirname(__file__))


def month_str_to_int(month: str) -> int:
    try:
        return list(calendar.month_name).index(month.capitalize())
    except ValueError:
        raise ValueError(f"Invalid month name: {month}")


def read_data(filename: str) -> list[dict]:
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Файл {filename} не найден!")
    data = []
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
        return data


def calculate_statistics(data: list[dict], month: int) -> tuple[int, int, dict[str, int], dict[str, int]]:
    birthdays_total = 0
    anniversaries_total = 0
    birthdays_per_department = {}
    anniversaries_per_department = {}
    for employee in data:
        if month == datetime.strptime(employee['birthday'], '%Y-%m-%d').month:
            birthdays_total += 1
            if employee['department'] not in birthdays_per_department:
                birthdays_per_department[employee['department']] = []
            birthdays_per_department[employee['department']].append(employee)
        if month == datetime.strptime(employee['hired_date'], '%Y-%m-%d').month:
            anniversaries_total += 1
            if employee['department'] not in anniversaries_per_department:
                anniversaries_per_department[employee['department']] = []
            anniversaries_per_department[employee['department']].append(employee)
    return birthdays_total, anniversaries_total, birthdays_per_department, anniversaries_per_department


def print_report(birthday_total: int, anniversary_total: int, birthdays_per_department: list[dict], anniversaries_per_department: list[dict], month: str, verbose=False):
    print(f"Report for {month} generated")
    print("--- Birthdays ---")
    print(f"Total: {birthday_total}")
    print("By department:")
    for department, employees in birthdays_per_department.items():
        print(f"- {department}: {len(employees)}")
        if verbose:
            for employee in employees:
                print(f"   {employee['name']}")
    print("--- Anniversaries ---")
    print(f"Total: {anniversary_total}")
    print("By department:")
    for department, employees in anniversaries_per_department.items():
        print(f"- {department}: {len(employees)}")
        if verbose:
            for employee in employees:
                print(f"   {employee['name']}")


def main():
    if len(sys.argv) != 3 and len(sys.argv) != 4:
        print("Правильное использование: python report.py <имя_файла> <месяц>")
        return
    filename = sys.argv[1]
    verbose = "-v" in sys.argv[3:]
    month = month_str_to_int(sys.argv[2])
    data = read_data(filename)
    birthdays_total, anniversaries_total, birthdays_per_department, anniversaries_per_department = calculate_statistics(data, month)
    print_report(birthdays_total, anniversaries_total, birthdays_per_department, anniversaries_per_department, sys.argv[2], verbose)


if __name__ == "__main__":
    main()
