from rich.traceback import install
import os

from app.models import (
    criar_tabelas,
    adicionar_usuario,
    listar_usuarios,
    buscar_usuario_por_id,
    deletar_usuario,
    adicionar_exercicio,
    listar_exercicios,
    listar_exercicios_por_usuario,
    atualizar_exercicio,
    deletar_exercicio,
)

from app.exercise import (
    formatar_nome_exercicio,
    validar_series,
    validar_nome_exercicio,
    validar_dia,
    formatar_dia,
    validar_repeticoes,
)

from app.user import (
    calcular_imc,
    classificar_imc,
    validar_idade,
    validar_peso,
    validar_altura,
)

install()


def exibir_menu():
    print("\n + " + "=" * 30)
    print("🏋️  SISTEMA APP TREINO 🏋️")
    print("=" * 30)
    print("1. Criar usuário")
    print("2. Listar usuários cadastrados")
    print("3. Listar todos os exercícios")
    print("4. Ver exercícios de um usuário")
    print("5. Adicionar exercício a um usuário existente")
    print("6. Editar exercício")
    print("7. Deletar exercício")
    print("8. Deletar usuário")
    print("0. Sair do sistema")
    print("=" * 30)


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def escolher_usuario():
    usuarios = listar_usuarios()

    if not usuarios:
        print("Nenhum usuário cadastrado ainda.")
        return None

    for usuario in usuarios:
        print(f"ID: {usuario['id']} - {usuario['nome']} {usuario['sobrenome']}")

    user_id = input("\nDigite o ID do usuário: ")

    if not user_id.isdigit():
        print("ID inválido!")
        return None

    if buscar_usuario_por_id(int(user_id)) is None:
        print("Usuário não encontrado!")
        return None

    return int(user_id)


def cadastrar_exercicios_para_usuario(user_id):
    while True:
        nome_exercicio = input("Digite o nome do exercício: ")
        series = input("Digite o número de séries: ")
        repeticoes = input("Digite o número de repetições: ")
        dia = input(
            "Digite o dia da semana "
            "(Segunda, Terça, Quarta, Quinta, Sexta, Sábado, Domingo): "
        )

        if (
            validar_nome_exercicio(nome_exercicio)
            and series.isdigit()
            and validar_series(int(series))
            and repeticoes.isdigit()
            and validar_repeticoes(int(repeticoes))
            and validar_dia(dia)
        ):
            adicionar_exercicio(
                user_id,
                formatar_nome_exercicio(nome_exercicio),
                int(series),
                formatar_dia(dia),
                int(repeticoes),
            )

            print("Exercício cadastrado com sucesso!")

        else:
            print("\nErro: nome, séries, repetições ou dia inválido!")

        outro = input("Deseja cadastrar mais um exercício? (s/n): ")

        if outro.lower() != "s":
            break


def cadastrar_usuario_menu():
    limpar_tela()
    print("---CADASTRAR NOVO USUÁRIO---")

    nome = input("Digite o nome do usuário: ").strip()
    sobrenome = input(f"Digite o seu sobrenome {nome}: ").strip()
    idade = input(f"Digite a sua idade {nome} {sobrenome}: ").strip()
    peso = input(f"Digite o seu peso (kg) {nome} {sobrenome}: ").strip()
    altura = input(f"Digite a sua altura (m) {nome} {sobrenome}: ").strip()

    if not nome or not sobrenome:
        print("\nErro: nome e sobrenome são obrigatórios.")
        return

    try:
        idade_i = int(idade)
        peso_f = float(peso.replace(",", "."))
        altura_f = float(altura.replace(",", "."))

    except ValueError:
        print("\nErro: idade, peso e altura devem ser números.")
        return

    if not (
        validar_idade(idade_i)
        and validar_peso(peso_f)
        and validar_altura(altura_f)
    ):
        print("\nErro: valores fora da faixa esperada (confira idade/peso/altura).")
        return

    user_id = adicionar_usuario(
        nome,
        sobrenome,
        idade_i,
        peso_f,
        altura_f,
    )

    imc = calcular_imc(peso_f, altura_f)

    print(
        f"\nUsuário {nome} cadastrado com sucesso! "
        f"IMC: {imc} ({classificar_imc(imc)})"
    )

    print("---CADASTRAR EXERCÍCIO PARA ESSE USUÁRIO---")
    cadastrar_exercicios_para_usuario(user_id)


def listar_usuarios_menu():
    limpar_tela()
    print("---Lista de usuários cadastrados---")

    usuarios = listar_usuarios()

    if not usuarios:
        print("Nenhum usuário cadastrado ainda.")
        return

    for usuario in usuarios:
        imc = calcular_imc(usuario["peso"], usuario["altura"])

        print("-" * 30)
        print(
            f"ID: {usuario['id']}, "
            f"Nome: {usuario['nome']} {usuario['sobrenome']}, "
            f"Idade: {usuario['idade']}, "
            f"Peso: {usuario['peso']}, "
            f"Altura: {usuario['altura']}, "
            f"IMC: {imc} ({classificar_imc(imc)})"
        )

    print("-" * 30)


def listar_exercicios_menu():
    limpar_tela()
    print("---Lista de todos os exercícios---")

    exercicios = listar_exercicios()

    if not exercicios:
        print("Nenhum exercício cadastrado ainda.")
        return

    for ex in exercicios:
        print("-" * 30)
        print(
            f"ID: {ex['id']}, "
            f"Usuário ID: {ex['user_id']}, "
            f"Exercício: {ex['nome_exercicio']}, "
            f"Séries: {ex['series']}, "
            f"Repetições: {ex['repeticoes']}, "
            f"Dia: {ex['dia']}"
        )

    print("-" * 30)


def listar_exercicios_usuario_menu():
    limpar_tela()
    print("---Exercícios por usuário---")

    user_id = escolher_usuario()

    if user_id is None:
        return

    exercicios = listar_exercicios_por_usuario(user_id)

    if not exercicios:
        print("Esse usuário ainda não tem exercícios cadastrados.")
        return

    for ex in exercicios:
        print("-" * 30)
        print(
            f"ID: {ex['id']}, "
            f"Exercício: {ex['nome_exercicio']}, "
            f"Séries: {ex['series']}, "
            f"Repetições: {ex['repeticoes']}, "
            f"Dia: {ex['dia']}"
        )

    print("-" * 30)


def adicionar_exercicio_menu():
    limpar_tela()
    print("---Adicionar exercício a usuário existente---")

    user_id = escolher_usuario()

    if user_id is not None:
        cadastrar_exercicios_para_usuario(user_id)


def editar_exercicio_menu():
    limpar_tela()
    print("---Editar exercício---")

    user_id = escolher_usuario()

    if user_id is None:
        return

    exercicios = listar_exercicios_por_usuario(user_id)

    if not exercicios:
        print("Esse usuário não tem exercícios para editar.")
        return

    for ex in exercicios:
        print(
            f"ID: {ex['id']} - "
            f"{ex['nome_exercicio']} "
            f"({ex['series']} séries, "
            f"{ex['repeticoes']} rep, "
            f"{ex['dia']})"
        )

    ex_id = input("Digite o ID do exercício a editar: ")

    if not ex_id.isdigit() or int(ex_id) not in [ex["id"] for ex in exercicios]:
        print("ID inválido!")
        return

    novo_nome = input("Novo nome (deixe em branco para não mudar): ")
    nova_series = input(
        "Novo número de séries (deixe em branco para não mudar): "
    )
    novas_repeticoes = input(
        "Novo número de repetições (deixe em branco para não mudar): "
    )
    novo_dia = input(
        "Novo dia (deixe em branco para não mudar): "
    )

    atualizar_exercicio(
        int(ex_id),
        formatar_nome_exercicio(novo_nome) if novo_nome.strip() else None,
        int(nova_series) if nova_series.isdigit() else None,
        formatar_dia(novo_dia)
        if novo_dia.strip() and validar_dia(novo_dia)
        else None,
        int(novas_repeticoes)
        if novas_repeticoes.isdigit()
        else None,
    )

    print("Exercício atualizado com sucesso!")


def deletar_exercicio_menu():
    limpar_tela()
    print("---Deletar exercício---")

    user_id = escolher_usuario()

    if user_id is None:
        return

    exercicios = listar_exercicios_por_usuario(user_id)

    if not exercicios:
        print("Esse usuário não tem exercícios para deletar.")
        return

    for ex in exercicios:
        print(
            f"ID: {ex['id']} - "
            f"{ex['nome_exercicio']} "
            f"({ex['series']} séries, "
            f"{ex['repeticoes']} rep, "
            f"{ex['dia']})"
        )

    ex_id = input("Digite o ID do exercício a deletar: ")

    if (
        ex_id.isdigit()
        and int(ex_id) in [ex["id"] for ex in exercicios]
        and deletar_exercicio(int(ex_id))
    ):
        print("Exercício deletado com sucesso!")
    else:
        print("ID inválido ou exercício não encontrado.")
        

def deletar_usuario_menu():
    limpar_tela()
    print("---Deletar usuário---")

    user_id = escolher_usuario()

    if user_id is None:
        return

    confirmacao = input(
        "Tem certeza? Isso apagará também os exercícios dele (s/n): "
    )

    if confirmacao.lower() == "s":
        if deletar_usuario(user_id):
            print("Usuário deletado com sucesso!")
        else:
            print("Usuário não encontrado.")


def main():
    criar_tabelas()
    limpar_tela()
    print("Bem-vindo ao sistema de treino!")

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario_menu()

        elif opcao == "2":
            listar_usuarios_menu()

        elif opcao == "3":
            listar_exercicios_menu()

        elif opcao == "4":
            listar_exercicios_usuario_menu()

        elif opcao == "5":
            adicionar_exercicio_menu()

        elif opcao == "6":
            editar_exercicio_menu()

        elif opcao == "7":
            deletar_exercicio_menu()

        elif opcao == "8":
            deletar_usuario_menu()

        elif opcao == "0":
            limpar_tela()
            print("Saindo do sistema...")
            break

        else:
            limpar_tela()
            print("Opção inválida! Escolha uma opção entre 0 e 8.")


if __name__ == "__main__":
    main()