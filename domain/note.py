class Nota:
    def __init__(self, nota, id_student, student_name, id_disciplina, subject_name):
        self.grade_data = [nota, id_student, student_name, id_disciplina, subject_name]

    def __str__(self):
        return f"Nota: {self.get_nota()}, student: {self.get_student_name()}, disciplina: {self.get_subject_name()}"

    def set_nota(self, nota):
        self.grade_data[0] = nota
    # def set_id_student(self, id_student):
    #     self.grade_data[1] = id_student
    # def set_student_name(self, student_name):
    #     self.grade_data[2] = student_name
    # def set_id_disciplina(self, id_disciplina):
    #     self.grade_data[3] = id_disciplina
    # def set_subject_name(self, subject_name):
    #     self.grade_data[4] = subject_name

    def get_nota(self):
        return self.grade_data[0]
    def get_id_student(self):
        return self.grade_data[1]
    def get_student_name(self):
        return self.grade_data[2]
    def get_id_disciplina(self):
        return self.grade_data[3]
    def get_subject_name(self):
        return self.grade_data[4]

    def to_dict(self):
        """Transformă obiectul într-un dicționar pentru salvare JSON"""
        return {
            "nota": self.get_nota(),
            "id_student": self.get_id_student(),
            "student_name": self.get_student_name(),
            "id_disciplina": self.get_id_disciplina(),
            "subject_name": self.get_subject_name()
        }

    @staticmethod
    def from_dict(d):
        """Creează un obiect Nota dintr-un dicționar"""
        return Nota(
            d["nota"],
            d["id_student"],
            d["student_name"],
            d["id_disciplina"],
            d["subject_name"]
        )