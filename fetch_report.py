import sys
import requests


def main():
    if len(sys.argv) < 3:
        print("Usage: python fetch_report.py <month> <department>")
        return

    month = sys.argv[1]
    department = sys.argv[2]

    url = "http://127.0.0.1:5000/anniversaries"
    params = {"month": month, "department": department}

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"Error fetching report: {e}")
        return

    print(f"Report for {department} department for {month} fetched.")
    print(f"Total: {data['total']}")

    if data['total'] > 0:
        print("Employees:")
        for emp in data['employees']:
            print(f"- {emp['hired_date']}, {emp['name']}")


if __name__ == "__main__":
    main()