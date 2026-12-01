import unittest
import os
import json

from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from logic.service import StudentService, DisciplinaService, NotaService
from domain.student import Student
from domain.disciplina import Disciplina
from domain.note import Nota

#               TESTS Domain
class TestDisciplina(unittest.TestCase):

    def test_set_id_disciplina(self):
        d = Disciplina(1, "Mate", "Popescu")
        d.set_id_disciplina(10)
        self.assertEqual(d.get_id_disciplina(), 10)

    def test_set_name(self):
        d = Disciplina(1, "Mate", "Popescu")
        d.set_name("Informatica")
        self.assertEqual(d.get_name(), "Informatica")

    def test_set_profesor(self):
        d = Disciplina(1, "Mate", "Popescu")
        d.set_profesor("Ionescu")
        self.assertEqual(d.get_profesor(), "Ionescu")

    def test_str_disciplina(self):
        d = Disciplina(1, "Mate", "Popescu")
        self.assertIn("idDisciplina: 1", str(d))
        self.assertIn("Nume: Mate", str(d))
        self.assertIn("Profesor: Popescu", str(d))

    def test_disciplina_to_dict(self):
        d = Disciplina(1, "Mate", "Popescu")
        dic = d.to_dict()
        self.assertEqual(dic["id_disciplina"], 1)
        self.assertEqual(dic["nume"], "Mate")
        self.assertEqual(dic["profesor"], "Popescu")

    def test_disciplina_from_dict(self):
        data = {"id_disciplina": 1, "nume": "Mate", "profesor": "Popescu"}
        d = Disciplina.from_dict(data)
        self.assertEqual(d.get_id_disciplina(), 1)
        self.assertEqual(d.get_name(), "Mate")
        self.assertEqual(d.get_profesor(), "Popescu")


class TestNota(unittest.TestCase):

    def test_set_nota(self):
        n = Nota(7, 1, "Alex", 10, "Mate")
        n.set_nota(9)
        self.assertEqual(n.get_nota(), 9)

    def test_str_nota(self):
        n = Nota(10, 1, "Alex", 10, "Mate")
        s = str(n)
        self.assertIn("Nota: 10", s)
        self.assertIn("student: Alex", s)
        self.assertIn("disciplina: Mate", s)

    def test_nota_to_dict(self):
        n = Nota(10, 1, "Alex", 10, "Mate")
        dic = n.to_dict()
        self.assertEqual(dic["nota"], 10)
        self.assertEqual(dic["id_student"], 1)
        self.assertEqual(dic["student_name"], "Alex")
        self.assertEqual(dic["id_disciplina"], 10)
        self.assertEqual(dic["subject_name"], "Mate")

    def test_nota_from_dict(self):
        data = {
            "nota": 10,
            "id_student": 1,
            "student_name": "Alex",
            "id_disciplina": 10,
            "subject_name": "Mate"
        }
        n = Nota.from_dict(data)
        self.assertEqual(n.get_nota(), 10)
        self.assertEqual(n.get_id_student(), 1)
        self.assertEqual(n.get_student_name(), "Alex")
        self.assertEqual(n.get_id_disciplina(), 10)
        self.assertEqual(n.get_subject_name(), "Mate")


class TestStudent(unittest.TestCase):

    def test_set_id_student(self):
        s = Student(1, "Alex")
        s.set_id_student(5)
        self.assertEqual(s.get_id_student(), 5)

    def test_set_name(self):
        s = Student(1, "Alex")
        s.set_name("Ion")
        self.assertEqual(s.get_name(), "Ion")

    def test_str_student(self):
        s = Student(1, "Alex")
        self.assertIn("ID: 1", str(s))
        self.assertIn("Nume: Alex", str(s))

    def test_student_to_dict(self):
        s = Student(1, "Alex")
        d = s.to_dict()
        self.assertEqual(d["id_student"], 1)
        self.assertEqual(d["name"], "Alex")

    def test_student_from_dict(self):
        data = {"id_student": 1, "name": "Alex"}
        s = Student.from_dict(data)
        self.assertEqual(s.get_id_student(), 1)
        self.assertEqual(s.get_name(), "Alex")

#               TEST STUDENT REPOSITORY
class TestStudentRepository(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_studenti.json"
        with open(self.test_file, "w") as f:
            json.dump([], f)
        self.repo = StudentRepository(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_adauga_student(self):
        s = Student(1, "Alex")
        self.repo.adauga_student(s)
        self.assertEqual(len(self.repo.get_all_students()), 1)

    def test_sterge_student(self):
        s = Student(1, "Alex")
        self.repo.adauga_student(s)
        self.repo.sterge_student(1)
        self.assertEqual(len(self.repo.get_all_students()), 0)

    def test_modifica_student(self):
        s = Student(1, "Alex")
        self.repo.adauga_student(s)
        self.repo.modifica_student(1, "Marco")
        self.assertEqual(self.repo.cauta_student(1).get_name(), "Marco")

    def test_cauta_student(self):
        s = Student(1, "Alex")
        self.repo.adauga_student(s)
        gasit = self.repo.cauta_student(1)
        self.assertIsNotNone(gasit)
        self.assertEqual(gasit.get_name(), "Alex")

    def test_cauta_dupa_nume(self):
        s = Student(1, "Alex")
        self.repo.adauga_student(s)
        gasit = self.repo.cauta_student_dupa_nume("Alex")
        self.assertIsNotNone(gasit)


#               TEST DISCIPLINA REPOSITORY
class TestDisciplinaRepository(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_discipline.json"
        with open(self.test_file, "w") as f:
            json.dump([], f)
        self.repo = DisciplinaRepository(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_adauga_disciplina(self):
        d = Disciplina(1, "Mate", "Popescu")
        self.repo.adauga_disciplina(d)
        self.assertEqual(len(self.repo.get_all_subjects()), 1)

    def test_sterge_disciplina(self):
        d = Disciplina(1, "Mate", "Popescu")
        self.repo.adauga_disciplina(d)
        self.repo.sterge_disciplina(1)
        self.assertEqual(len(self.repo.get_all_subjects()), 0)

    def test_modifica_disciplina(self):
        d = Disciplina(1, "Mate", "Popescu")
        self.repo.adauga_disciplina(d)
        self.repo.modifica_disciplina(1, "Info", "Ionescu")
        gasit = self.repo.cauta_disciplina(1)
        self.assertEqual(gasit.get_name(), "Info")
        self.assertEqual(gasit.get_profesor(), "Ionescu")

    def test_cautare(self):
        d = Disciplina(1, "Mate", "Popescu")
        self.repo.adauga_disciplina(d)
        self.assertIsNotNone(self.repo.cauta_disciplina_dupa_nume("Mate"))


#               TEST NOTA REPOSITORY
class TestNotaRepository(unittest.TestCase):

    def setUp(self):
        self.test_file = "test_note.json"
        with open(self.test_file, "w") as f:
            json.dump([], f)
        self.repo = NotaRepository(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_asignare_nota(self):
        n = Nota(10, 1, "Alex", 1, "Mate")
        self.repo.asignare_nota(n)
        self.assertEqual(len(self.repo.get_all_grades()), 1)

    def test_get_student_subject_grades(self):
        n1 = Nota(10, 1, "Alex", 1, "Mate")
        n2 = Nota(9, 1, "Alex", 1, "Mate")
        self.repo.asignare_nota(n1)
        self.repo.asignare_nota(n2)

        note = self.repo.get_student_subject_grades(1, 1)
        self.assertEqual(len(note), 2)


#               TEST STUDENT SERVICE
class TestStudentService(unittest.TestCase):

    def setUp(self):
        self.repo = StudentRepository("test_s.json")
        self.repo._studenti = []  # evităm fișierele
        self.service = StudentService(self.repo)

    def test_adauga_student(self):
        self.service.adauga_student(1, "Alex")
        self.assertEqual(len(self.service.get_all_students()), 1)

    def test_get_all_students_in_order(self):
        self.service.adauga_student(2, "Andrei")
        self.service.adauga_student(1, "Alex")
        lista = self.service.get_all_students_in_order()
        self.assertEqual(len(lista), 2)

    def test_sterge_student(self):
        self.service.adauga_student(1, "Alex")
        self.service.sterge_student(1)
        self.assertEqual(len(self.service.get_all_students()), 0)

    def test_student_duplicat(self):
        self.service.adauga_student(1, "Alex")
        with self.assertRaises(ValueError):
            self.service.adauga_student(1, "Altul")

    def test_modifica(self):
        self.service.adauga_student(1, "Alex")
        self.service.modifica_student(1, "Marco")
        self.assertEqual(self.repo.cauta_student(1).get_name(), "Marco")

    def test_cautare_student(self):
        self.service.adauga_student(1, "Alex")
        self.assertIsNotNone(self.service.cauta_student(1))

    def test_cautare_dupa_nume(self):
        self.service.adauga_student(1, "Alex")
        self.assertIsNotNone(self.service.cauta_student("Alex"))

    def test_cautare_stud_inexistent(self):
        self.service.adauga_student(1, "Alex")
        self.assertIsNone(self.service.cauta_student(2), None)


#               TEST DISCIPLINA SERVICE
class TestDisciplinaService(unittest.TestCase):

    def setUp(self):
        self.repo = DisciplinaRepository("test_d.json")
        self.repo._discipline = []
        self.service = DisciplinaService(self.repo)

    def test_adauga_disciplina(self):
        self.service.adauga_disciplina(1, "Mate", "Popescu")
        self.assertEqual(len(self.service.get_all_subjects()), 1)

    def test_duplicat(self):
        self.service.adauga_disciplina(1, "Mate", "Popescu")
        with self.assertRaises(ValueError):
            self.service.adauga_disciplina(1, "Info", "Ionescu")

    def test_modifica(self):
        self.service.adauga_disciplina(1, "Mate", "Popescu")
        self.service.modifica_disciplina(1, "Info", "Ionescu")
        d = self.repo.cauta_disciplina(1)
        self.assertEqual(d.get_name(), "Info")
        self.assertEqual(d.get_profesor(), "Ionescu")

    def test_cautare_disciplina(self):
        self.service.adauga_disciplina(1, "Mate", "Popescu")
        self.assertIsNotNone(self.service.cauta_disciplina(1))


#               TEST NOTA SERVICE
class TestNotaService(unittest.TestCase):

    def setUp(self):
        self.repo_n = NotaRepository("test_n.json")
        self.repo_n._note = []

        self.repo_s = StudentRepository("test_s2.json")
        self.repo_s._studenti = [Student(1, "Alex")]

        self.repo_d = DisciplinaRepository("test_d2.json")
        self.repo_d._discipline = [Disciplina(1, "Mate", "Popescu")]

        self.service = NotaService(self.repo_n, self.repo_s, self.repo_d)

    def test_asignare_nota(self):
        self.service.asignare_nota(10, 1, "Alex", 1, "Mate")
        self.assertEqual(len(self.service.get_all_grades()), 1)

    def test_media(self):
        self.service.asignare_nota(10, 1, "Alex", 1, "Mate")
        self.service.asignare_nota(8, 1, "Alex", 1, "Mate")
        _, medie = self.service.get_student_subject_grades(1, 1)
        self.assertEqual(medie, 9)

    def test_subject_grades(self):
        self.service.asignare_nota(10, 1, "Alex", 1, "Mate")
        res = self.service.get_subject_grades("Mate")
        self.assertEqual(res[0][2], 10)

    def test_top_students(self):
        self.service.asignare_nota(10, 1, "Alex", 1, "Mate")
        top = self.service.get_top_students(1)
        self.assertEqual(top[0][0], "Alex")

    def test_passing(self):
        self.service.asignare_nota(6, 1, "Alex", 1, "Mate")
        passed = self.service.get_passing_students(1)
        self.assertEqual(len(passed), 1)


# RULARE TESTE
if __name__ == "__main__":
    unittest.main()
