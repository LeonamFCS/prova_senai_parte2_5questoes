//Aluno: Leonam Fonseca da Conceição Silva
//Data: 07/12/2026
//Professor: Rodrigo Medeiros Vilela
nome = input("Nome: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))

if (n1 + n2) / 2 >= 60.0:
    print(f"Parabéns {nome}, APROVADO!")
else:
    print(f"Atenção {nome}, RECUPERAÇÃO!")
