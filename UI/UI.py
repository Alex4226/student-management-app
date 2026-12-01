class MenuUI:
    def __init__(self):
        pass

    def get_option(self):
        print("1. Printare lista")
        print("2. Adaugare")
        print("3. Stergere")
        print("4. Modificare")
        print("5. Cautare")
        print("6. Asignare nota")
        print("7. Random")
        print("8. Vreau sa vad statisticile")
        opt = int(input("Introduceti optiunea dorita: "))

        subopt = None

        if opt == 1:
            print("a. Printare lista studenti")
            print("b. Printare lista discipline")
            print("c. Printare lista note")
            subopt = input("Introduceti suboptiunea dorita: ")

        elif opt == 2:
            print("a. Adaugare student")
            print("b. Adaugare disciplina")
            subopt = input("Introduceti suboptiunea dorita: ")

        elif opt == 3:
            print("a. Stergere student")
            print("b. Stergere disciplina")
            subopt = input("Introduceti suboptiune dorita: ")

        elif opt == 4:
            print("a. Modificare student")
            print("b. Modificare disciplina")
            subopt = input("Introduceti suboptiune dorita: ")

        elif opt == 5:
            print("a. Cautare student")
            print("b. Cautare disciplina")
            subopt = input("Introduceti suboptiune dorita: ")

        elif opt == 6:
            subopt = 'a'

        elif opt == 7:
            subopt = 'b'
        elif opt == 8:
            print("a. Lista studenti, cu notele de la o materie")
            print("b. Primi 20% din studenti dupa media generala")
            print("c. Lista studenti, cu media peste 5 la o materie")
            subopt = input("Introduceti suboptiune dorita: ")

        if not 1 <= opt <= 8:
            subopt = 'z'

        return opt, subopt
