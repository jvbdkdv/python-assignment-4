import os

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if not os.path.exists(self.filename):
            raise FileNotFoundError(f"File {self.filename} is not found.")
        print(f"File {self.filename} is found.")

    def create_output_folder(self, folder="output"):
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Folder '{folder}' is created.")
        else:
            print(f"Folder '{folder}' is already exists.")