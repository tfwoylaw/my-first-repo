
# Класс студента
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    # Добавление оценки
    def add_grade(self, grade):
        self.grades.append(grade)

    # Подсчёт среднего балла
    def average_grade(self):
        if len(self.grades) == 0:
            return 0

        total = 0
        for grade in self.grades:
            total += grade

        return total / len(self.grades)


# Функция вывода информации о студенте
def print_student(student):
    print("Имя студента:", student.name)
    print("Оценки:", student.grades)
    print("Средний балл:", student.average_grade())


# Функция проверки хорошего студента
def is_good_student(student):
    return student.average_grade() >= 4


# Создание студента
student1 = Student("Таня")

student1.add_grade(5)
student1.add_grade(4)
student1.add_grade(5)

# Вывод информации
print_student(student1)

if is_good_student(student1):
    print("Студент хорошо учится!")
else:
    print("Студенту нужно подтянуть оценки.")
