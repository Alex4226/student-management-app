from domain.student import Student
from domain.disciplina import Disciplina
from domain.note import Nota
import json

class StudentRepository:
    def __init__(self, filename = "studenti.json"):
        self._studenti = [] # Init lista studenti
        self._filename = filename
        self.load_from_file()

    def save_to_file(self):
        """Salvează lista de studenți în fișier JSON"""
        with open(self._filename, "w") as f:
            json.dump([s.to_dict() for s in self._studenti], f, indent=4)

    def load_from_file(self):
        """Încarcă lista de studenți din fișier JSON"""
        try:
            with open(self._filename, "r") as f:
                lista = json.load(f)
                self._studenti = [Student.from_dict(d) for d in lista]
        except FileNotFoundError:
            self._studenti = []

    def get_all_students(self):
        return self._studenti # Returnare lista studenti

    def adauga_student(self, student: Student):
        """
        Functie de adaugare studenti
        student - obiectul clasei de student
        """
        self._studenti.append(student)

    def sterge_student(self, id_student):
        """
        Functie de stergere studenti
        id_student - integer, id_student > 0
        """
        self._studenti = [s for s in self._studenti if s.get_id_student() != id_student]

    def modifica_student(self, id_student, new_name):
        """
        Functie de modificare studenti
        id_student - integer, id_student > 0
        new_name - string
        """
        for s in self._studenti:
            if s.get_id_student() == id_student:
                s.set_name(new_name)

    def cauta_student(self, id_student):
        """
        Functie de cautare studenti
        id_student - integer, id_student > 0
        returneaza un obiect al clasei de student daca il gaseste sau None in caz contrar
        """
        for s in self._studenti:
            if s.get_id_student() == id_student:
                return s
        return None

    def cauta_student_dupa_nume(self, nume):
        """
        Functie de cautare studenti dupa nume
        nume - string
        returneaza un obiect al clasei de student daca il gaseste sau None in caz contrar
        """
        for s in self._studenti:
            if s.get_name() == nume:
                return s
        return None

    def cauta_student_dupa_nume_recursiv(self, nume, iteratie = 0):
        if iteratie == len(self._studenti):
            return None
        if self._studenti[iteratie].get_name() == nume:
            return self._studenti[iteratie]
        return cauta_student_dupa_nume(nume, iteratie + 1)



class DisciplinaRepository:
    def __init__(self, filename="discipline.json"):
        self._discipline = []
        self._filename = filename
        self.load_from_file()  # Încarcă automat la inițializare

    # ------------------ Salvare / Încărcare ------------------
    def save_to_file(self):
        with open(self._filename, "w") as f:
            json.dump([d.to_dict() for d in self._discipline], f, indent=4)

    def load_from_file(self):
        try:
            with open(self._filename, "r") as f:
                lista = json.load(f)
                self._discipline = [Disciplina.from_dict(d) for d in lista]
        except FileNotFoundError:
            self._discipline = []

    # ------------------ Operatii CRUD ------------------
    def get_all_subjects(self):
        return self._discipline

    def adauga_disciplina(self, disciplina: Disciplina):
        self._discipline.append(disciplina)
        self.save_to_file()

    def sterge_disciplina(self, id_disciplina):
        self._discipline = [d for d in self._discipline if d.get_id_disciplina() != id_disciplina]
        self.save_to_file()

    def modifica_disciplina(self, id_disciplina, new_name, new_profesor):
        for d in self._discipline:
            if d.get_id_disciplina() == id_disciplina:
                d.set_name(new_name)
                d.set_profesor(new_profesor)
        self.save_to_file()

    def cauta_disciplina(self, id_disciplina):
        for d in self._discipline:
            if d.get_id_disciplina() == id_disciplina:
                return d
        return None

    def cauta_disciplina_dupa_nume(self, nume):
        for d in self._discipline:
            if d.get_name() == nume:
                return d
        return None



class NotaRepository:
    def __init__(self, filename="note.json"):
        self._note = []
        self._filename = filename
        self.load_from_file()

    # ------------------ Salvare / Încărcare ------------------
    def save_to_file(self):
        with open(self._filename, "w") as f:
            json.dump([n.to_dict() for n in self._note], f, indent=4)

    def load_from_file(self):
        try:
            with open(self._filename, "r") as f:
                lista = json.load(f)
                self._note = [Nota.from_dict(d) for d in lista]
        except FileNotFoundError:
            self._note = []

    # ------------------ Operatii CRUD ------------------
    def get_all_grades(self):
        return self._note

    def asignare_nota(self, nota: Nota):
        self._note.append(nota)
        self.save_to_file()

    def get_student_subject_grades(self, id_student, id_disciplina):
        return [n for n in self._note if n.get_id_student() == id_student and n.get_id_disciplina() == id_disciplina]