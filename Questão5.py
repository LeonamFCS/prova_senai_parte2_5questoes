//Aluno: Leonam Fonseca da Conceição Silva
//Data: 07/12/2026
//Professor: Rodrigo Medeiros Vilela
def calcular_desconto(preco, percentual):
    return preco - (preco * percentual / 100)

p = float(input("Preço: "))
d = float(input("Desconto (%): "))
print(f"Valor final: R$ {calcular_desconto(p, d):.2f}")
