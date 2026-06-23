import os


class Loger:
    def __init__(self):
        self.folder_name = "Saved logs"


    def log_to_file(self, file_name, data):
        folder_name = self.folder_name
        os.makedirs(folder_name, exist_ok=True)
        file_path = os.path.join(folder_name, f"{file_name}.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            for entry in data:
                f.write(f"{entry}\n\n\n")