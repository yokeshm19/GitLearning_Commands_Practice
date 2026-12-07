employees = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "David"},
    {"id": 3, "name": "Sarah"}
]


def search_employee(name):
    for employee in employees:
        if employee["name"].lower() == name.lower():
            return employee

    return "Employee not found"


print(search_employee("David"))