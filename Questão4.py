//Aluno: Leonam Fonseca da Conceição Silva
//Data: 07/12/2026
//Professor: Rodrigo Medeiros Vilela
idades = [14, 18, 22, 15, 30, 17, 19]
maiores, menores = 0, 0
for idade in idades:
    if idade >= 18:
        maiores += 1
    else:
        menores += 1
print(f"Maiores: {maiores} | Menores: {menores}")
