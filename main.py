from student import Student
from school_control import School_Control

student_list = []
school_control = School_Control(student_list)


def show_menu():
    print("\n" + "=" * 40)
    print("SISTEMA DE CONTROL ESCOLAR")
    print("=" * 40)
    print("1. Registrar los datos del estudiante")
    print("2. Mostrar los datos del estudiante")
    print("3. Cambiar datos del estudiante")
    print("4. Salir del sistema")
    print("=" * 40)


def register_student():
    print("\n--- REGISTRAR ESTUDIANTE ---")
    first_name = input("Ingrese el nombre: ")
    last_name = input("Ingrese el apellido paterno: ")
    second_name = input("Ingrese el apellido materno: ")
    age = int(input("Ingrese la edad: "))
    id_student = input("Ingrese la matrícula: ")
    career = input("Ingrese la carrera: ")
    score = float(input("Ingrese la calificación: "))

    student = Student(first_name, last_name, second_name, age, id_student, career, score)
    student_list.append(student)
    print("\nEstudiante registrado exitosamente.")


def show_students():
    print("\n--- DATOS DE ESTUDIANTES ---")
    if len(student_list) == 0:
        print("No hay estudiantes registrados.")
    else:
        school_control.show_student_data(student_list)


def change_student():
    print("\n--- CAMBIAR DATOS DE ESTUDIANTE ---")
    if len(student_list) == 0:
        print("No hay estudiantes registrados.")
        return

    id_student = input("Ingrese la matrícula del estudiante a modificar: ")
    new_career = input("Ingrese la nueva carrera: ")
    new_score = float(input("Ingrese la nueva calificación: "))

    if school_control.change_student_data(id_student, new_career, new_score):
        print("\nDatos actualizados exitosamente.")
    else:
        print("\nNo se encontró un estudiante con esa matrícula.")


def main():
    while True:
        show_menu()
        option = input("\nSeleccione una opción: ")

        if option == "1":
            register_student()
        elif option == "2":
            show_students()
        elif option == "3":
            change_student()
        elif option == "4":
            print("\nHasta luego!")
            break
        else:
            print("\nOpción no válida. Por favor, seleccione una opción del 1 al 4.")


if __name__ == "__main__":
    main()
