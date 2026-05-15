import json

class ResultSaver:
    def __init__(self, data, outfile):
        self.data = data
        self.outfile = outfile

    def save_json(self):
        try:
            with open(self.outfile, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
            print(f"Result is safe {self.outfile}")
        except Exception as e:
            print(f"Error: {e}")