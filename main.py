from operator import truediv

from data.repository import StudentRepository, DisciplinaRepository, NotaRepository
from domain.student import Student
from domain.disciplina import Disciplina
from domain.note import Nota
from UI.UI import MenuUI
from UI.user_interface_operations import MenuController
from logic.service import StudentService, DisciplinaService, NotaService


def main():

    ask_type = int(input("1. Salvare in fisiere / 2. Salvare in memorie? Alegeti optiunea: "))

    if ask_type == 1:
        USE_FILE = True
    else:
        USE_FILE = False

    if USE_FILE:
        student_repo = StudentRepository("studenti.json")
        subject_repo = DisciplinaRepository("discipline.json")
        grade_repo = NotaRepository("note.json")
    else:
        student_repo = StudentRepository()  # memorie
        subject_repo = DisciplinaRepository()
        grade_repo = NotaRepository()

    student_service = StudentService(student_repo)
    subject_service = DisciplinaService(subject_repo)
    grade_service = NotaService(grade_repo, student_repo, subject_repo)

    while True:
        ui = MenuUI()
        opt, subopt = ui.get_option()
        if 1 <= opt <= 8 and 'a' <= subopt <= 'c':
            controller = MenuController(student_service, subject_service, grade_service)
            controller.handle(opt, subopt)
        else:
            print("Optiune invalida, reincercati!")


if __name__ == '__main__':
    main()