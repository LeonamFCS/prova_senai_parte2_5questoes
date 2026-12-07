//Aluno: Leonam Fonseca da Conceição Silva
//Data: 07/12/2026
//Professor: Rodrigo Medeiros Vilela
clientes = []
for i in range(5):
    clientes.append(input("Nome do cliente: "))
for pos, nome in enumerate(clientes, start=1):
    print(f"{pos} - {nome}")
