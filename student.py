from person import Person


class Student(Person):

    def __init__(self, first_name, last_name, second_name, age, id_student, career, score):
        super().__init__(first_name, last_name, second_name, age)
        self.__id_student = id_student
        self.__career = career
        self.__score = score

    @property
    def id_student(self):
        return self.__id_student

    @id_student.setter
    def id_student(self, id_student):
        self.__id_student = id_student

    @property
    def career(self):
        return self.__career

    @career.setter
    def career(self, career):
        self.__career = career

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, score):
        self.__score = score