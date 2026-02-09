class School_Control:

    def __init__(self, student_list=None):
        if student_list is None:
            student_list = []
        self.__student_list = student_list

    @property
    def student_list(self):
        return self.__student_list

    @student_list.setter
    def student_list(self, student_list):
        self.__student_list = student_list

    def show_student_data(self, student_list):
        for student in student_list:
            print(
                f"Name: {student.first_name} {student.last_name} {student.second_name}, Age: {student.age}, ID: {student.id_student}, Career: {student.career}, Score: {student.score}")

    def change_student_data(self, id_student, new_career, new_score):
        for student in self.__student_list:
            if student.id_student == id_student:
                student.career = new_career
                student.score = new_score
                return True
        return False