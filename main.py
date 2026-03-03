# main.py

from academic_management import AcademicManagementSystem


def main():
    system = AcademicManagementSystem("student_data")

    system.store_student_info("2026-001", "Nkuge didier", "l5 NIT B")
  
    system.read_student_info()


if __name__ == "__main__":
    main()