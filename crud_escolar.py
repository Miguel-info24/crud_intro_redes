import os

def gerar_id(arquivo):
    if not os.path.exists(arquivo):
        return 1

    with open(arquivo, "r") as arq:
        linhas = arq.readlines()
        if not linhas:
            return 1
        ultimo_id = int(linhas[-1].split(",")[0])
        return ultimo_id + 1

def salvar(arquivo, texto):
    with open(arquivo, "a") as arq:
        arq.write(texto + "\n")

def listar(arquivo):
    if not os.path.exists(arquivo):
        print("Nenhum dado encontrado.")
        return []

    with open(arquivo, "r") as arq:
        linhas = [linha.strip() for linha in arq]
        for l in linhas:
            print(l)
        return linhas

def sobrescrever(arquivo, linhas):
    with open(arquivo, "w") as arq:
        for linha in linhas:
            arq.write(linha + "\n")

def criar_aluno():
    nome = input("Nome: ")
    idade = input("Idade: ")
    id_aluno = gerar_id("alunos.txt")

    salvar("alunos.txt", f"{id_aluno},{nome},{idade}")
    print("Aluno cadastrado!")

def listar_alunos():
    listar("alunos.txt")

def atualizar_aluno():
    id_aluno = input("ID do aluno: ")
    linhas = listar("alunos.txt")
    novas = []

    for l in linhas:
        dados = l.split(",")
        if dados[0] == id_aluno:
            nome = input("Novo nome: ")
            idade = input("Nova idade: ")
            novas.append(f"{id_aluno},{nome},{idade}")
        else:
            novas.append(l)

    sobrescrever("alunos.txt", novas)

def deletar_aluno():
    id_aluno = input("ID do aluno: ")
    linhas = listar("alunos.txt")
    novas = [l for l in linhas if l.split(",")[0] != id_aluno]

    sobrescrever("alunos.txt", novas)

def criar_turma():
    nome = input("Nome da turma: ")
    id_turma = gerar_id("turmas.txt")

    salvar("turmas.txt", f"{id_turma},{nome}")
    print("Turma criada!")

def listar_turmas():
    listar("turmas.txt")

def criar_disciplina():
    nome = input("Nome da disciplina: ")
    id_disc = gerar_id("disciplinas.txt")

    salvar("disciplinas.txt", f"{id_disc},{nome}")
    print("Disciplina criada!")

def listar_disciplinas():
    listar("disciplinas.txt")

def vincular_aluno_turma():
    id_aluno = input("ID do aluno: ")
    id_turma = input("ID da turma: ")

    salvar("aluno_turma.txt", f"{id_aluno},{id_turma}")
    print("Aluno vinculado à turma!")

def vincular_turma_disciplina():
    id_turma = input("ID da turma: ")
    id_disc = input("ID da disciplina: ")

    salvar("turma_disciplina.txt", f"{id_turma},{id_disc}")
    print("Turma vinculada à disciplina!")

def menu():
    while True:
        print("\n=== SISTEMA ESCOLAR ===")
        print("1 - Criar aluno")
        print("2 - Listar alunos")
        print("3 - Atualizar aluno")
        print("4 - Deletar aluno")
        print("5 - Criar turma")
        print("6 - Listar turmas")
        print("7 - Criar disciplina")
        print("8 - Listar disciplinas")
        print("9 - Vincular aluno à turma")
        print("10 - Vincular turma à disciplina")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1": criar_aluno()
        elif op == "2": listar_alunos()
        elif op == "3": atualizar_aluno()
        elif op == "4": deletar_aluno()
        elif op == "5": criar_turma()
        elif op == "6": listar_turmas()
        elif op == "7": criar_disciplina()
        elif op == "8": listar_disciplinas()
        elif op == "9": vincular_aluno_turma()
        elif op == "10": vincular_turma_disciplina()
        elif op == "0": break
        else: print("Opção inválida!")


menu()