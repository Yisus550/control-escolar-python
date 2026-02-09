class Person:
    def __init__(self, first_name, last_name, second_name, age):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__second_name = second_name
        self.__age = age

    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, name):
        self.__first_name = name

    @property
    def last_name(self):
        return self.__last_name

    @last_name.setter
    def last_name(self, last_name):
        self.__last_name = last_name

    @property
    def second_name(self):
        return self.__second_name

    @second_name.setter
    def second_name(self, second_name):
        self.__second_name = second_name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        self.__age = age

    def show_info(self):
        print("Name:", self.__name)
        print("Last Name:", self.__last_name)
        print("Second Name:", self.__second_name)
        print("Age:", self.__age)
