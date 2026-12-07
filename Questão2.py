//Aluno: Leonam Fonseca da Conceição Silva
//Data: 07/12/2026
//Professor: Rodrigo Medeiros Vilela
qtd = 0
total = 0.0

while (preco := float(input("Preço (0 para sair): "))) != 0:
    qtd += 1
    total += preco

print(f"Quantidade de itens: {qtd}")
print(f"Valor total: R$ {total:.2f}")
