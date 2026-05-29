class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def add_grade(self, grade):
        try:
            grade = float(grade)
            if 0 <= grade <= 100:
                self.__grades.append(grade)
                print(f"Success: Added grade {grade} for {self.name}.")
            else:
                print("Error: Grade must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number for the grade.")

    def get_average(self):
        if not self.__grades:
            return 0.0
        return sum(self.__grades) / len(self.__grades)

    def display_info(self):
        print("-" * 30)
        print(f"Student Profile: {self.name}")
        print(f"ID Number: {self.student_id}")
        print(f"Current Average: {self.get_average():.2f}")
        print("-" * 30)



if __name__ == "__main__":

    student1 = Student("Abin Philip", "CS-2026")


    student1.add_grade(88)
    student1.add_grade(92)
    student1.add_grade("A+")


    student1.display_info()