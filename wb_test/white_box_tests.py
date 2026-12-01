import unittest
from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from logic.service import StudentService, DisciplinaService, NotaService

# ------------------- TEST STUDENTI ------------------- #
class TestStudentServiceWhiteBox(unittest.TestCase):

    def setUp(self):
        self.repo = StudentRepository()
        self.repo._students = []  # reset
        self.service = StudentService(self.repo)

    def test_get_all_students(self):
        self.service.adauga_student(1, "Alex")
        studenti = self.service.get_all_students()


    def test_adauga_student(self):
        self.service.adauga_student(1, "Alex")
        studenti = self.service.get_all_students()
        self.assertEqual(len(studenti), 1)
        self.assertEqual(studenti[0].get_name(), "Alex")

    def test_sterge_student(self):
        self.service.adauga_student(1, "Alex")
        self.service.sterge_student(1)
        self.assertEqual(len(self.service.get_all_students()), 0)

    def test_modifica_student(self):
        self.service.adauga_student(1, "Alex")
        self.service.modifica_student(1, "Andrei")
        studenti = self.service.get_all_students()
        self.assertEqual(studenti[0].get_name(), "Andrei")

    def test_cautare_student(self):
        self.service.adauga_student(1, "Alex")
        student = self.service.cauta_student(1)
        self.assertEqual(student.get_name(), "Alex")
        student = self.service.cauta_student("Alex")
        self.assertEqual(student.get_id_student(), 1)


# ------------------- TEST DISCIPLINE ------------------- #
class TestDisciplinaServiceWhiteBox(unittest.TestCase):

    def setUp(self):
        self.repo = DisciplinaRepository()
        self.repo._discipline = []  # reset
        self.service = DisciplinaService(self.repo)

    def test_adauga_disciplina(self):
        self.service.adauga_disciplina(101, "Matematica", "Popescu")
        discipline = self.service.get_all_subjects()
        self.assertEqual(len(discipline), 1)
        self.assertEqual(discipline[0].get_name(), "Matematica")
        self.assertEqual(discipline[0].get_profesor(), "Popescu")

    def test_sterge_disciplina(self):
        self.service.adauga_disciplina(102, "Fizica", "Ionescu")
        self.service.sterge_disciplina(102)
        self.assertEqual(len(self.service.get_all_subjects()), 0)

    def test_modifica_disciplina(self):
        self.service.adauga_disciplina(103, "Biologie", "Popescu")
        self.service.modifica_disciplina(103, "Chimie", "Ionescu")
        disciplina = self.service.cauta_disciplina(103)
        self.assertEqual(disciplina.get_name(), "Chimie")
        self.assertEqual(disciplina.get_profesor(), "Ionescu")

    def test_cautare_disciplina(self):
        self.service.adauga_disciplina(104, "Istorie", "Popescu")
        disciplina = self.service.cauta_disciplina(104)
        self.assertEqual(disciplina.get_name(), "Istorie")
        disciplina = self.service.cauta_disciplina("Istorie")
        self.assertEqual(disciplina.get_name(), "Istorie")


# ------------------- TEST NOTE ------------------- #
class TestNotaServiceWhiteBox(unittest.TestCase):

    def setUp(self):
        # Repositoriile
        self.student_repo = StudentRepository()
        self.student_repo._students = []

        self.disciplina_repo = DisciplinaRepository()
        self.disciplina_repo._discipline = []

        self.nota_repo = NotaRepository()
        self.nota_repo._note = []

        # Serviciile
        self.student_service = StudentService(self.student_repo)
        self.disciplina_service = DisciplinaService(self.disciplina_repo)
        self.nota_service = NotaService(self.nota_repo, self.student_repo, self.disciplina_repo)

        # Adăugăm studenți și discipline de bază
        self.student_service.adauga_student(201, "Alex")
        self.student_service.adauga_student(202, "Maria")
        self.student_service.adauga_student(203, "George")

        self.disciplina_service.adauga_disciplina(301, "Matematica", "Popescu")
        self.disciplina_service.adauga_disciplina(302, "Info", "Ionescu")

    # ----------------- Test asignare nota ----------------- #
    def test_asignare_nota(self):
        self.nota_service.asignare_nota(9, 201, "Alex", 301, "Matematica")
        note = self.nota_repo.get_all_grades()
        gasita = None
        for n in note:
            if n.get_id_student() == 201 and n.get_id_disciplina() == 301:
                gasita = n
                break

        self.assertIsNotNone(gasita)
        self.assertEqual(gasita.get_nota(), 9)
        self.assertEqual(gasita.get_student_name(), "Alex")
        self.assertEqual(gasita.get_subject_name(), "Matematica")

    # ----------------- Test optiunea 8a ----------------- #
    def test_optiunea_8a(self):
        self.nota_service.asignare_nota(9, 201, "Alex", 301, "Matematica")
        self.nota_service.asignare_nota(10, 201, "Alex", 302, "Info")
        self.nota_service.asignare_nota(7, 202, "Maria", 302, "Info")

        disciplina = self.disciplina_service.cauta_disciplina("Matematica")
        id_disciplina = disciplina.get_id_disciplina()
        studenti = self.student_service.get_all_students_in_order()

        rezultate = []
        for student in studenti:
            lista_note, media = self.nota_service.get_student_subject_grades(student.get_id_student(), id_disciplina)
            rezultate.append((student.get_name(), [n.get_nota() for n in lista_note], media))

        # Rezultatul așteptat
        self.assertEqual(rezultate, [
            ("Alex", [9], 9.0),
            ("George", [], 0),
            ("Maria", [], 0)
        ])

    # ----------------- Test optiunea 8b (top studenti) ----------------- #
    def test_optiunea_8b_top_studenti(self):
        # Note pentru calcul top
        self.nota_service.asignare_nota(10, 203, "George", 301, "Matematica")
        self.nota_service.asignare_nota(9, 202, "Maria", 301, "Matematica")
        self.nota_service.asignare_nota(10, 203, "George", 302, "Info")

        top_students = self.nota_service.get_top_students(procent=0.2)
        self.assertEqual(len(top_students), 0)

    # ----------------- Test optiunea 8c (studenti cu media peste 5) ----------------- #
    def test_optiunea_8c_studenti_media_peste_5(self):
        # Note pentru calcul media
        self.nota_service.asignare_nota(6, 201, "Alex", 301, "Matematica")
        self.nota_service.asignare_nota(4, 202, "Maria", 301, "Matematica")
        self.nota_service.asignare_nota(7, 203, "George", 301, "Matematica")

        disciplina = self.disciplina_service.cauta_disciplina("Matematica")
        id_disciplina = disciplina.get_id_disciplina()
        studenti = self.student_service.get_all_students_in_order()

        rezultat = []
        for student in studenti:
            lista_note, media = self.nota_service.get_student_subject_grades(student.get_id_student(), id_disciplina)
            if media >= 5:
                rezultat.append([student.get_name(), media])

        self.assertEqual(rezultat, [
            ["Alex", 6],
            ["George", 7]
        ])



if __name__ == "__main__":
    unittest.main()
