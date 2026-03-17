''' Problema:
 Um professor precisa calcular a média de três notas de um aluno.
 Se a média for maior ou igual a 7, o aluno está aprovado.
 Caso a média for menor que 7 e maior que 4 o aluno fará a final,
 e se a média for menor ou igual a 4 o aluno está reprovado.

 O programa deve:
 - Receber três notas
 - Calcular a média
 - Informar se o aluno foi aprovado ou reprovado'''

# Receber as notas do aluno
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Calcular a média
media = (nota1 + nota2 + nota3) / 3

# Verificar se o aluno foi aprovado ou reprovado
if media >= 7:
    print(f"A média do aluno é {media:.2f}. O aluno está aprovado.")
elif media > 4:
    print(f"A média do aluno é {media:.2f}. O aluno fará a final.")
else:
    print(f"A média do aluno é {media:.2f}. O aluno está reprovado.")