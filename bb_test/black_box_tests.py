import unittest
from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from logic.service import StudentService, DisciplinaService, NotaService

class TestNotaServiceBlackBox(unittest.TestCase):

    def setUp(self):
        self.student_repo = StudentRepository()
        self.student_repo._students = []
        self.disciplina_repo = DisciplinaRepository()
        self.disciplina_repo._discipline = []
        self.nota_repo = NotaRepository()
        self.nota_repo._note = []

        self.student_service = StudentService(self.student_repo)
        self.disciplina_service = DisciplinaService(self.disciplina_repo)
        self.nota_service = NotaService(self.nota_repo, self.student_repo, self.disciplina_repo)

        # Adaugare date initiale
        self.student_service.adauga_student(201, "Alex")
        self.disciplina_service.adauga_disciplina(301, "Matematica", "Popescu")

    def test_asignare_nota_corecta(self):
        # Asignare nota corecta
        self.nota_service.asignare_nota(9, 201, "Alex", 301, "Matematica")
        note = self.nota_repo.get_all_grades()
        self.assertEqual(len(note), 1)
        n = note[0]
        self.assertEqual(n.get_nota(), 9)
        self.assertEqual(n.get_student_name(), "Alex")
        self.assertEqual(n.get_subject_name(), "Matematica")


if __name__ == "__main__":
    unittest.main()
