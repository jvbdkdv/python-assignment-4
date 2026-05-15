import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = [row for row in reader]
            print(f"Records loaded: {len(self.students)}")
        except Exception as e:
            print(f"Read error CSV: {e}")

    def preview(self):
        for row in self.students[:5]:
            print(row)