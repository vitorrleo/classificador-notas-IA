# 1. Dados
notas_turma = (input ("Digite as notas dos alunos: ").split())
notas = [float (nota) for nota in notas_turma]

# 2. Funções
def prever_situacao_aluno (nota, media):
    if nota >= media + 1:
        return "Aluno muito acima da média"
    elif nota >= media:
        return "Aluno acima da média"
    else:
        return "Aluno abaixo da média"

def calcular_media (notas):
    return sum (notas) / len(notas)

def classificar_turma (media):
    if media >= 7.5:
        return "Turma muito acima da média"
    elif media >= 6.5:
        return "Turma na média"
    else: 
        return "Turma abaixo da média"

# 3. Execução
media = calcular_media (notas)

print ("\n---Classificação da turma---")

print (f"A média da turma é: {media:.2f}")

novo_aluno = float (input ("\n Qual é a nota do novo aluno? "))
situacao = prever_situacao_aluno (novo_aluno, media)
print(f"Novo aluno: {situacao}")

print ("\n---Análise dos Alunos---")

for nota in notas:
    print (prever_situacao_aluno (nota, media))

acima = 0
abaixo = 0

for nota in notas:
    resultado = prever_situacao_aluno(nota, media)
    if resultado == "Aluno muito acima da média" or resultado == "Aluno acima da média":
        acima += 1
    else:
        abaixo += 1

print("\n-- Classficação dos Alunos --")

print(f"Alunos acima da média: {acima}")
print(f"Alunos abaixo da média: {abaixo}")

print ("\n--- Análise da Turma ---")

media_turma = classificar_turma(media)
print(f"Resumo da turma: {media_turma}")