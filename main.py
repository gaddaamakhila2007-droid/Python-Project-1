
import csv
import json

def calculate_grade(total):
    average = total / 3

    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"


def read_students(filename):
    students = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            marks = [
                int(row["Python"]),
                int(row["Java"]),
                int(row["Database"])
            ]

            total = sum(marks)

            students.append({
                "name": row["Name"],
                "total": total,
                "grade": calculate_grade(total)
            })

    return students


def read_api_data(filename):
    with open(filename, "r") as file:
        return json.load(file)


def main():
    students = read_students("students.csv")
    api_data = read_api_data("sample_api.json")

    result = {
        "students": students,
        "supplementary_data": api_data
    }

    with open("output.json", "w") as file:
        json.dump(result, file, indent=4)

    print("PROJECT COMPLETED!")
    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
