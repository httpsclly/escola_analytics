from models import (
    cadastrar_aluno,
    cadastrar_disciplina,
    lancar_nota,
    calcular_media_geral_aluno_ano,
    classificar_situacao,
)


def menu():
    print("\n=== Boletim Analytics ===")
    print("1 - Cadastrar aluno")
    print("2 - Cadastrar disciplina")
    print("3 - Lançar nota")
    print("4 - Ver média e situação do aluno no ano")
    print("5 - Sair")


def opcao_cadastrar_aluno():
    nome = input("Nome do aluno: ")
    matricula = input("Matrícula do aluno: ")
    try:
        cadastrar_aluno(nome, matricula)
        print("✅ Aluno cadastrado com sucesso!")
    except Exception as e:
        print("❌ Erro ao cadastrar aluno:", e)


def opcao_cadastrar_disciplina():
    nome = input("Nome da disciplina: ")
    try:
        cadastrar_disciplina(nome)
        print("✅ Disciplina cadastrada com sucesso!")
    except Exception as e:
        print("❌ Erro ao cadastrar disciplina:", e)


def opcao_lancar_nota():
    matricula = input("Matrícula do aluno: ")
    disciplina = input("Nome da disciplina (exatamente como cadastrou): ")
    ano = int(input("Ano letivo (ex: 2025): "))
    periodo = int(input("Período (1, 2, 3, 4...): "))
    nota = float(input("Nota (ex: 7.5): "))

    try:
        lancar_nota(matricula, disciplina, ano, periodo, nota)
        print("✅ Nota lançada com sucesso!")
    except Exception as e:
        print("❌ Erro ao lançar nota:", e)


def opcao_ver_media_e_situacao():
    matricula = input("Matrícula do aluno: ")
    ano = int(input("Ano letivo (ex: 2025): "))

    media = calcular_media_geral_aluno_ano(matricula, ano)
    situacao, chance = classificar_situacao(media)

    if media is None:
        print("Nenhuma nota encontrada para esse aluno nesse ano.")
    else:
        print(f"\nMédia geral do aluno {matricula} em {ano}: {media:.2f}")
        print(f"Situação: {situacao}")
        print(f"Tem chance de passar? {chance}")


def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            opcao_cadastrar_aluno()
        elif opcao == "2":
            opcao_cadastrar_disciplina()
        elif opcao == "3":
            opcao_lancar_nota()
        elif opcao == "4":
            opcao_ver_media_e_situacao()
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    main()
