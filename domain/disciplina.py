class Disciplina:
    def __init__(self, id_disciplina, nume, profesor):
        # self.id_disciplina = id_disciplina
        # self.nume = nume
        # self.profesor = profesor
        self.subject_data = [id_disciplina, nume, profesor]

    def __str__(self): # Ce se afiseaza din obiectul disciplina
        return f"idDisciplina: {self.get_id_disciplina()}, Nume: {self.get_name()}, Profesor: {self.get_profesor()}"

    def set_id_disciplina(self, id_disciplina):
        self.subject_data[0] = id_disciplina # Setare id disciplina
    def set_name(self, nume):
        self.subject_data[1] = nume # Setare nume disciplina
    def set_profesor(self, profesor):
        self.subject_data[2] = profesor # Setare profesor disciplina

    def get_id_disciplina(self):
        return self.subject_data[0] # Returnare id discilpina
    def get_name(self):
        return self.subject_data[1] # Returnare nume disciplina
    def get_profesor(self):
        return self.subject_data[2] # Returnare profesor disciplina

    def to_dict(self):
        """Transformă obiectul într-un dicționar pentru salvare JSON"""
        return {
            "id_disciplina": self.get_id_disciplina(),
            "nume": self.get_name(),
            "profesor": self.get_profesor(),
        }

    @staticmethod
    def from_dict(d):
        """Creează un obiect Disciplina dintr-un dicționar"""
        return Disciplina(d["id_disciplina"], d["nume"], d["profesor"])