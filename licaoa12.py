valor_emprestimo = float(input("valor do Emprestimo:R$"))
salario_mensal = float(input("seu salario:R$"))
quantidade_meses = int(input("em quantos meses quer pagar?"))
prestacao = valor_emprestimo/quantidade_meses

limite_30_por_cento = salario_mensal * 0.30

print('-'*30)
print(f"parcela calculada:R$ {prestacao:.2f}")
print(f"seu limite de 30%: R${limite_30_por_cento:.2f}")
print('-'*30)

if prestacao <= limite_30_por_cento:
    print("status: \033[32memprestimo aprovado!\033[m")
    print("a parcela cabe no seu orcamento.")
else:
    print("status: \033[31memprestimo negado! \033[m")
    print(f"a parcela de R$ {prestacao:.2f}excede o limite de 30% do seu salario.")