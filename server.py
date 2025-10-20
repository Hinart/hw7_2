from flask import Flask, request, jsonify
import csv
import calendar
from datetime import datetime
import os
from report import month_str_to_int, read_data


app = Flask(__name__)


@app.route("/birthdays")
def birthdays():
    month = request.args.get("month")
    if not month:
        return jsonify({"Errror": "missing 'month' parametr"}), 400
    month_num = month_str_to_int(month)
    data = read_data("database.csv")

    employees = [
        {"name": emp["name"], "birthday": emp["birthday"]}
        for emp in data
        if datetime.strptime(emp["birthday"], "%Y-%m-%d").month == month_num
    ]

    return jsonify({"total": len(employees), "employees": employees})


@app.route("/anniversaries")
def get_anniversaries():
    month = request.args.get("month")
    department = request.args.get("department")

    if not month:
        return jsonify({"error": "Missing 'month' parametr"}), 400

    month_num = month_str_to_int(month)
    data = read_data("database.csv")
    employees = [
        {
            "id": i + 1,
            "name": emp["name"],
            "hired_date": datetime.strptime(emp["hired_date"], "%Y-%m-%d")
        }
        for i, emp in enumerate(data)
        if datetime.strptime(emp["hired_date"], "%Y-%m-%d").month == month_num
        and (not department or emp["department"].lower() == department.lower())
    ]
    return jsonify({"total": len(employees), "employees": employees})


if __name__ == "__main__":
    app.run(debug=True)
