import csv
import json


INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    with open(INPUT_FILENAME) as csv_f:
        records = [record for record in csv.DictReader(csv_f)]

    with open(OUTPUT_FILENAME, "w") as json_f:
        json.dump(records, json_f, indent=4)


if __name__ == '__main__':
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
