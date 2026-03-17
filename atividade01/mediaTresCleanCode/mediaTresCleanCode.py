''' Problema:
 Um professor precisa calcular a média de três notas de um aluno.
 Se a média for maior ou igual a 7, o aluno está aprovado.
 Caso a média for menor que 7 e maior que 4 o aluno fará a final,
 e se a média for menor ou igual a 4 o aluno está reprovado.

 O programa deve:
 - Receber três notas
 - Calcular a média
 - Informar se o aluno foi aprovado ou reprovado'''

def calculate_average(grades):
    for grade in grades:
        if grade < 0 or grade > 10:
            raise ValueError("Nota inválida. As notas devem estar entre 0 e 10.")
    return sum(grades) / len(grades)



def average_student():
    grade1 = float(input("Digite a primeira nota: "))
    grade2 = float(input("Digite a segunda nota: "))
    grade3 = float(input("Digite a terceira nota: "))

    average = calculate_average([grade1, grade2, grade3])

    if average >= 7:
        print(f"A média do aluno é {average:.2f}. O aluno está aprovado.")
    elif average > 4:
        print(f"A média do aluno é {average:.2f}. O aluno fará a final.")
    else:
        print(f"A média do aluno é {average:.2f}. O aluno está reprovado.")


while wait := input("Deseja calcular a média de um aluno? (s/n): ").lower() == 's':
    average_student()
print("Programa encerrado.")