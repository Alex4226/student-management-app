class Student:
    def __init__(self, id_student, name):
        # self.id_student = id_student
        # self.name = name
        # self.note = note
        self.student_data = [id_student, name]

    def __str__(self): # Ce se afiseaza din obiectul student
        return f"ID: {self.get_id_student()}, Nume: {self.get_name()}"

    def set_id_student(self, id_student):
        self.student_data[0] = id_student # setare id student
    def set_name(self, name):
        self.student_data[1] = name # setare nume student

    def get_id_student(self):
        return self.student_data[0] # returnare id student
    def get_name(self):
        return self.student_data[1] # returnare nume student

    def to_dict(self):
        """Transforma obiectul intr-un dictionar
            Returneaza dictionar
        """
        return {"id_student": self.get_id_student(), "name": self.get_name()}

    @staticmethod
    def from_dict(d):
        """Transforma dictionarul intr-un obiect
            Returneaza un obiect al clasei student
        """
        return Student(d["id_student"], d["name"])