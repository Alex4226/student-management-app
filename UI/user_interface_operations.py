from gen_ran.gen_random import *

class MenuController:
    def __init__(self, student_service, subject_service, grade_service):
        self.student_service = student_service
        self.subject_service = subject_service
        self.grade_service = grade_service

    def handle(self, option, suboption):
        if option == 1:
            if suboption == 'a':  # Printare Studenti
                studenti = self.student_service.get_all_students()
                if len(studenti) == 0:
                    print("Nu exista studenti")
                else:
                    for s in studenti:
                        print(s)

            elif suboption == 'b':  # Printare Discipline
                discipline = self.subject_service.get_all_subjects()
                if len(discipline) == 0:
                    print("Nu exista discipline")
                else:
                    for d in discipline:
                        print(d)

            elif suboption == 'c':
                note = self.grade_service.get_all_grades()
                if len(note) == 0:
                    print("Nu exista note")
                else:
                    for n in note:
                        print(n)

        elif option == 2:
            if suboption == 'a':  # Adaugare student
                id_student = int(input("ID Student: "))
                name = input("Nume Student: ")
                self.student_service.adauga_student(id_student, name)
                print("Adaugare efectuata cu succes!")

            elif suboption == 'b':  # Adaugare disciplina
                id_disciplina = int(input("ID Disciplina: "))
                name = input("Nume Disciplina: ")
                profesor = input("Profesor: ")
                self.subject_service.adauga_disciplina(id_disciplina, name, profesor)
                print("Adaugare efectuata cu succes!")

        elif option == 3:
            if suboption == 'a':  # Stergere student
                id_student = int(input("Student ID: "))
                self.student_service.sterge_student(id_student)
                print("Stergere efectuata cu succes!")

            elif suboption == 'b':  # Stergere disciplina
                id_disciplina = int(input("Discipline ID: "))
                self.subject_service.sterge_disciplina(id_disciplina)
                print("Stergere efectuata cu succes!")

        elif option == 4:
            if suboption == 'a':  # Modificare student
                id_student = int(input("ID Student: "))
                new_name = input("Nume nou Student: ")
                self.student_service.modifica_student(id_student, new_name)
                print("Modificare efectuata cu succes!")

            elif suboption == 'b':  # Modificare disciplina
                id_disciplina = int(input("ID Disciplina: "))
                new_name = input("Nume nou disciplina: ")
                new_profesor = input("Profesor nou: ")
                self.subject_service.modifica_disciplina(id_disciplina, new_name, new_profesor)
                print("Modificare efectuata cu succes!")

        elif option == 5:
            if suboption == 'a':  # Cautare student
                id_or_name = input("Introduceti numele sau ID-ul studentului: ")
                student = self.student_service.cauta_student(id_or_name)
                if student is not None:
                    print(student)
                else:
                    print("Student inexistent")

            elif suboption == 'b':  # Cautare disciplina
                id_or_name = input("Introduceti numele sau ID-ul disciplinei: ")
                disciplina = self.subject_service.cauta_disciplina(id_or_name)
                if disciplina is not None:
                    print(disciplina)
                else:
                    print("Disciplina inexistenta")

        elif option == 6:
            id_student = int(input("Introduceti ID-ul studentului: "))
            id_subject = int(input("Introduceti ID-ul disciplinei: "))
            grade = int(input("Introduceti nota asignata: "))

            student = self.student_service.cauta_student(id_student)
            disciplina = self.subject_service.cauta_disciplina(id_subject)

            while student is None:
                print("Student inexistent, reintroduceti id-ul")
                id_student = input("Introduceti ID-ul studentului: ")
                student = self.student_service.cauta_student(id_student)
            while disciplina is None:
                print("Disciplina inexistenta, reintroduceti id-ul")
                id_disciplina = input("Introduceti ID-ul discipline: ")
                disciplina = self.subject_service.cauta_disciplina(id_disciplina)
            while not 0 < grade <= 10:
                print("Nota este invalida, reincercati")
                grade = int(input("Introduceti nota asignata: "))


            student_name = student.get_name()
            subject_name = disciplina.get_name()
            # self.student_service.asignare_note_student(id_or_name_student, grade, id_or_name_subject)
            # self.subject_service.asignare_nota_disciplina(id_or_name_subject, grade, id_or_name_subject)
            self.grade_service.asignare_nota(grade, id_student, student_name, id_subject, subject_name)
            print("Asignare efectuata cu succes!")

        elif option == 7:
            gen_random_entities(self.student_service, self.subject_service)
            print("Generare efectuata cu succes!")

        elif option == 8:
            if suboption == 'a':
                nume_disciplina = input("Introduceti numele disciplinei: ")
                sort_opt = input("Introduceti sort option: ")

                rezultat = self.grade_service.get_subject_grades(nume_disciplina, sort_opt)

                if rezultat is not None:
                    for rez in rezultat:
                        student = rez[0]
                        note = [n.get_nota() for n in rez[1]]
                        media = rez[2]
                        print(f"Student: {student}, note: {note}, media: {media}")
            elif suboption == 'b':
                sort_opt = input("Introduceti tipul de sortare: ")
                rezultat = self.grade_service.get_top_students(sort_opt = sort_opt)
                for nume, medie in rezultat:
                    print(f"Student: {nume}, medie: {medie}")
            elif suboption == 'c':
                nume_disciplina = input("Introduceti numele disciplinei: ")
                disciplina = self.subject_service.cauta_disciplina(nume_disciplina)
                if disciplina is not None:
                    id_disciplina = disciplina.get_id_disciplina()
                    rezultat = self.grade_service.get_passing_students(id_disciplina)

                    for nume, medie in rezultat:
                        print(f"Student: {nume}, media: {medie}")
                else:
                    print("Disciplina inexistenta!")