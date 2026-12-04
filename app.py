"""Ponto de entrada do sistema Locadora Filme Fácil."""
import utils
import clientes
import filmes
import locacoes
import relatorios


def exibir_menu_principal():
    utils.cabecalho_principal()
    print("\nMENU PRINCIPAL")
    print("1 - Gerenciar Clientes")
    print("2 - Gerenciar Filmes")
    print("3 - Alugar Filme")
    print("4 - Devolver Filme")
    print("5 - Relatórios")
    print("0 - Sair do Sistema")
    utils.linha()


def main():
    while True:
        exibir_menu_principal()
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "1":
            clientes.menu_clientes()
        elif opcao == "2":
            filmes.menu_filmes()
        elif opcao == "3":
            locacoes.menu_alugar()
        elif opcao == "4":
            locacoes.menu_devolver()
        elif opcao == "5":
            relatorios.menu_relatorios()
        elif opcao == "0":
            print("\nObrigado por usar o Locadora Filme Fácil. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()