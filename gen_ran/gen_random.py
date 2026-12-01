import random
import string
from logic.service import StudentService, DisciplinaService
from domain import student, disciplina


def random_string(min_len = 3, max_len = 50):
    length = random.randint(min_len, max_len)
    return ''.join(random.choices(string.ascii_letters, k = length))

def gen_random_entities(student_service: StudentService, subject_service: DisciplinaService):
     entity_type = random.randint(1, 2)
     nr_of_entities = random.randint(1, 15)

     for i in range(nr_of_entities):
         id_entity = random.randint(1000, 9999)
         random_name = random_string()

         if entity_type == 1:
             student_service.adauga_student(id_entity, random_name)
         else:
             random_profesor = random_string()
             subject_service.adauga_disciplina(id_entity, random_name, random_profesor)