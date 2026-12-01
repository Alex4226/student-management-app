from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from domain.student import Student
from domain.disciplina import Disciplina
from domain.note import Nota
from utils.utilities import sortare_generala
from utils.utilities import *

class StudentService:
    def __init__(self, repo: StudentRepository):
        self.__repo = repo # Init lista

    def get_all_students(self):
        return self.__repo.get_all_students() # returnare lista studenti

    def get_all_students_in_order(self):
        ordered_list = self.__repo.get_all_students()
        for i in range(len(ordered_list) - 1):
            for j in range(i + 1, len(ordered_list)):
                if ordered_list[i].get_name() > ordered_list[j].get_name():
                    ordered_list[i], ordered_list[j] = ordered_list[j], ordered_list[i]
        return ordered_list


    def adauga_student(self, id_student, nume):
        """
        Functie adaugare student
        id_student - integer, id_student > 0
        nume - string
        """
        if self.__repo.cauta_student(id_student):
            raise ValueError(f"Student cu ID {id_student} există deja!")
        student = Student(id_student, nume)
        self.__repo.adauga_student(student)

    def sterge_student(self, id_student):
        """
        Functie stergere student
        id_student - integer, id_student > 0
        """
        self.__repo.sterge_student(id_student)

    def modifica_student(self, id_student, new_name):
        """
        Functie modificare student
        id_student - integer, id_student > 0
        new_name - string
        """
        self.__repo.modifica_student(id_student, new_name)

    def cauta_student(self, id_or_name):
        """
        Functie cautare student
        id_or_name - integer sau string, id_or_name > 0
        returneaza un obiect al clasei de student daca il gaseste sau None in caz contrar
        """
        if type(id_or_name) == str:
            if id_or_name.isnumeric():
                id_or_name = int(id_or_name)
        if type(id_or_name) == int:
            return self.__repo.cauta_student(id_or_name)
        elif type(id_or_name) == str:
            return self.__repo.cauta_student_dupa_nume_recursiv(id_or_name)
        else:
            print("Input invalid!")
            return None



class DisciplinaService:
    def __init__(self, repo: DisciplinaRepository):
        self.__repo = repo # Init lista discipline

    def get_all_subjects(self):
        return self.__repo.get_all_subjects() # returnare lista discipline

    def adauga_disciplina(self, id_disciplina, nume, profesor):
        """
        Functie adaugare disciplina
        id_disciplina - integer, id_disciplina > 0
        nume - string
        profesor - string
        """
        if self.__repo.cauta_disciplina(id_disciplina):
            raise ValueError(f"Disciplina cu ID {id_disciplina} exista deja!")
        disciplina = Disciplina(id_disciplina, nume, profesor)
        self.__repo.adauga_disciplina(disciplina)

    def sterge_disciplina(self, id_disciplina):
        """
        Functie stergere disciplina
        id_disciplina - integer, id_disciplina > 0
        """
        self.__repo.sterge_disciplina(id_disciplina)

    def modifica_disciplina(self, id_disciplina, new_name, new_profesor):
        """
        Functie modificare disciplina
        id_disciplina - integer, id_disciplina > 0
        new_name - string
        new_profesor - string
        """
        self.__repo.modifica_disciplina(id_disciplina, new_name, new_profesor)

    def cauta_disciplina(self, id_or_name):
        """
        Functie cautare disciplina dupa nume sau ID
        id_or_name - integer sau string, id_or_name > 0
        returneaza un obiect al clasei disciplina daca il gaseste sau None in caz contrar
        """
        if type(id_or_name) == str:
            if id_or_name.isnumeric():
                id_or_name = int(id_or_name)
        if type(id_or_name) == int:
            return self.__repo.cauta_disciplina(id_or_name)
        elif type(id_or_name) == str:
            return self.__repo.cauta_disciplina_dupa_nume(id_or_name)
        else:
            print("Input invalid!")
            return None


class NotaService:
    def __init__(self, repo: NotaRepository, student_repo: StudentRepository, disciplina_repo: DisciplinaRepository):
        self.__repo = repo
        self.__student_repo = student_repo
        self.__disciplina_repo = disciplina_repo

    def get_all_grades(self):
        return self.__repo.get_all_grades()

    def asignare_nota(self, nota, id_student, student_name, id_disciplina, subject_name):
        """
        Functie asignare nota student
        nota - integer, 0 < nota <= 10
        id_student - integer, id_student > 0
        id_disciplina - integer, id_disciplina > 0
        """
        new_nota = Nota(nota, id_student, student_name, id_disciplina, subject_name)
        self.__repo.asignare_nota(new_nota)

    def get_student_subject_grades_recursiv(self, grade_list, average, iteration):
        """
        Functie calculare medie recursiv
        :param grade_list: array
        :param average: int
        :param iteration: int
        :return: media recursiv
        """
        if iteration == len(grade_list):
            return average / iteration
        average += grade_list[iteration].get_nota()

        return self.get_student_subject_grades_recursiv(grade_list, average, iteration + 1)

    def get_student_subject_grades(self, id_student, id_disciplina):
        """
        Functie extragere note student de la o materie + o functie recursiva calculare medie
        id_student - integer, id_student > 0
        id_disciplina - integer, id_disciplina > 0
        returneaza lista de note si media notelor
        """
        grade_list = self.__repo.get_student_subject_grades(id_student, id_disciplina)

        # average = 0
        # for grade in grade_list:
        #     average += grade.get_nota()
        #
        # if len(grade_list) != 0:
        #     average /= len(grade_list)

        if len(grade_list) == 0:
            return grade_list, 0

        average = self.get_student_subject_grades_recursiv(grade_list, 0, 0)

        return grade_list, average





    def get_subject_grades(self, nume_disciplina, sort_opt = "selection"):
        """
        Functie cautare student si lista note de la o materie
        :param nume_disciplina: string
        :return: lista cu toti studentii si notele la o materie
        """
        disciplina = self.__disciplina_repo.cauta_disciplina_dupa_nume(nume_disciplina)

        if disciplina is None:
            return None

        id_disciplina = disciplina.get_id_disciplina()
        studenti = self.__student_repo.get_all_students()

        results = []
        for student in studenti:
            id_student = student.get_id_student()
            lista_note, media = self.get_student_subject_grades(id_student, id_disciplina)

            results.append([ student.get_name(), lista_note, media ])

        # results.sort(key=lambda entry: entry[0].lower())
        sortare_generala(sort_opt, results, key = lambda entry: (entry[0].lower(), -entry[2]))

        return results

    def get_student_global_average(self, id_student):
        """
        Calculează media generală a studentului, pe baza tuturor disciplinelor.
        Returnează: media sau 0 dacă nu există note.
        """
        subjects = self.__disciplina_repo.get_all_subjects()
        total = 0
        cnt = 0
        for subject in subjects:
            id_disciplina = subject.get_id_disciplina()
            _, media = self.get_student_subject_grades(id_student, id_disciplina)
            total += media
            cnt += 1

        if cnt == 0:
            return 0

        return total / cnt

    def get_top_students(self, procent=0.2, sort_opt = "selection"):
        """
        Functie de afisare primi 20% din studenti
        procent - float
        returneaza lista de studenti
        """
        students = self.__student_repo.get_all_students()
        results = []

        for student in students:
            id_student = student.get_id_student()
            avg = self.get_student_global_average(id_student)
            results.append([student.get_name(), avg])

        # sortare descrescător
        # results.sort(key=lambda x: x[1], reverse=True)
        sortare_generala(sort_opt, results, key = lambda x: (-x[1], x[0].lower), reverse = False)

        k = int(len(results) * procent)
        return results[:k]

    def get_passing_students(self, id_disciplina):
        """
        Functie studenti cu media peste 5 la o materie
        id_disciplina - integer, id_disciplina > 0
        returneaza lista de studenti cu media lor
        """
        students = self.__student_repo.get_all_students()
        results = []

        for student in students:
            id_student = student.get_id_student()
            _, media = self.get_student_subject_grades(id_student, id_disciplina)
            if media >= 5:
                results.append([student.get_name(), media])

        return results