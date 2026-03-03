
from pathlib import Path

class AcademicManagementSystem:
    def __init__(self, directory_path):
     
        self.directory_path = Path(directory_path)
        self.directory_path.mkdir(parents=True, exist_ok=True)

        self.file_path = self.directory_path / "students.txt"

    def store_student_info(self, reg_no, name, level):
       
        with self.file_path.open(mode='a', encoding='utf-8') as file:
            file.write(f"RegNo: {reg_no}\n")
            file.write(f"Name: {name}\n")
            file.write(f"Level: {level}\n")
            file.write("------------------\n")

        print("Student record saved successfully.\n")

    def read_student_info(self):
       
        if not self.file_path.exists():
            print("No student records found.\n")
            return

        with self.file_path.open(mode='r', encoding='utf-8') as file:
            content = file.read()

        if content.strip() == "":
            print("No student records available.\n")
        else:
            print("===== STORED STUDENT RECORDS =====")
            print(content)