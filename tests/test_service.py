import unittest
from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from logic.service import StudentService, DisciplinaService, NotaService

# ------------------- TEST STUDENTI ------------------- #
class TestStudentService(unittest.TestCase):

    def setUp(self):
        self.repo = StudentRepository()
        self.repo._students = []  # reset lista studenti
        self.service = StudentService(self.repo)

    def test_adauga_student(self):
        self.service.adauga_student(1, "Alex")
        studenti = self.service.get_all_students()
        self.assertEqual(len(studenti), 1)
        self.assertEqual(studenti[0].get_name(), "Alex")

    def test_sterge_student(self):
        self.service.adauga_student(2, "Maria")
        self.service.sterge_student(2)
        self.assertEqual(len(self.service.get_all_students()), 0)

    def test_modifica_student(self):
        self.service.adauga_student(3, "Andrei")
        self.service.modifica_student(3, "Ion")
        studenti = self.service.get_all_students()
        self.assertEqual(studenti[0].get_name(), "Ion")

    def test_cautare_student(self):
        self.service.adauga_student(4, "George")
        student = self.service.cauta_student(4)
        self.assertEqual(student.get_name(), "George")
        student = self.service.cauta_student("George")
        self.assertEqual(student.get_id_student(), 4)


# ------------------- TEST DISCIPLINE ------------------- #
class TestDisciplinaService(unittest.TestCase):

    def setUp(self):
        self.repo = DisciplinaRepository()
        self.repo._discipline = []  # reset lista discipline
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
class TestNotaService(unittest.TestCase):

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

        # adăugăm studenți
        self.student_service.adauga_student(201, "Alex")
        self.student_service.adauga_student(202, "Maria")
        self.student_service.adauga_student(203, "George")

        # adăugăm discipline
        self.disciplina_service.adauga_disciplina(301, "Matematica", "Popescu")
        self.disciplina_service.adauga_disciplina(302, "Info", "Ionescu")

    def test_optiunea_8a(self):
        # note pentru opțiunea 8a (lista cu notele unui student la o materie)
        self.nota_service.asignare_nota(9, 201, "Alex", 301, "Matematica")
        self.nota_service.asignare_nota(7, 202, "Maria", 301, "Matematica")
        self.nota_service.asignare_nota(10, 201, "Alex", 301, "Matematica")

        disciplina = self.disciplina_service.cauta_disciplina("Matematica")
        id_disciplina = disciplina.get_id_disciplina()
        studenti = self.student_service.get_all_students_in_order()

        rezultate = []
        for student in studenti:
            lista_note, media = self.nota_service.get_student_subject_grades(student.get_id_student(), id_disciplina)
            rezultate.append((student.get_name(), [n.get_nota() for n in lista_note], media))

        # sortare după nume pentru consistență
        rezultate.sort(key=lambda x: x[0])

        self.assertEqual(rezultate, [
            ("Alex", [9, 10], 9.5),
            ("George", [], 0.0),
            ("Maria", [7], 7.0)
        ])

    def test_optiunea_8b_top_studenti(self):
        # note pentru top 20%
        self.nota_service.asignare_nota(10, 201, "Alex", 301, "Matematica")
        self.nota_service.asignare_nota(9, 202, "Maria", 301, "Matematica")
        self.nota_service.asignare_nota(10, 203, "George", 301, "Matematica")
        self.nota_service.asignare_nota(8, 201, "Alex", 302, "Info")
        self.nota_service.asignare_nota(7, 202, "Maria", 302, "Info")
        self.nota_service.asignare_nota(10, 203, "George", 302, "Info")

        top_students = self.nota_service.get_top_students(procent=0.2)
        self.assertEqual(len(top_students), 0)

    def test_optiunea_8c_studenti_media_peste_5(self):
        # note pentru studenți cu media peste 5
        self.nota_service.asignare_nota(6, 201, "Alex", 301, "Matematica")
        self.nota_service.asignare_nota(6, 201, "Alex", 302, "Info")
        self.nota_service.asignare_nota(3, 202, "Maria", 301, "Matematica")
        self.nota_service.asignare_nota(7, 202, "Maria", 302, "Info")
        self.nota_service.asignare_nota(7, 203, "George", 301, "Matematica")
        self.nota_service.asignare_nota(8, 203, "George", 302, "Info")

        rezultat = []
        for student in self.student_service.get_all_students_in_order():
            medii = []
            for disciplina in self.disciplina_service.get_all_subjects():
                lista_note, media = self.nota_service.get_student_subject_grades(
                    student.get_id_student(), disciplina.get_id_disciplina()
                )
                if lista_note:
                    medii.append(media)
            media_generala = sum(medii) / len(medii) if medii else 0
            if media_generala >= 5:
                rezultat.append([student.get_name(), media_generala])

        # sortare după nume pentru consistență
        rezultat.sort(key=lambda x: x[0])

        self.assertEqual(rezultat, [
            ["Alex", 6.0],
            ["George", 7.5],
            ["Maria", 5.0]
        ])



if __name__ == "__main__":
    unittest.main()
