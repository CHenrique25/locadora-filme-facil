"""CRUD de Filmes (dados em memória, em lista)."""
import utils

filmes = []
_proximo_id = 1
ANO_MINIMO = 1888  # ano do primeiro filme da história
ANO_MAXIMO = 2100


def buscar_por_id(id_filme):
    for filme in filmes:
        if filme["id"] == id_filme:
            return filme
    return None


def cadastrar_filme():
    global _proximo_id
    utils.titulo("CADASTRAR FILME")
    titulo = utils.ler_texto("Título: ")
    genero = utils.ler_texto("Gênero: ")
    ano = utils.ler_inteiro("Ano de lançamento: ", ANO_MINIMO, ANO_MAXIMO)
    preco = utils.ler_decimal("Preço da diária (R$): ")
    copias = utils.ler_inteiro("Quantidade de cópias: ", minimo=1)
    filmes.append({
        "id": _proximo_id, "titulo": titulo, "genero": genero, "ano": ano,
        "preco_diaria": preco, "copias_total": copias, "copias_disponiveis": copias,
    })
    print(f"\nFilme cadastrado com sucesso! (ID {_proximo_id})")
    _proximo_id += 1


def _imprimir_filme(f):
    print(f"ID {f['id']} | {f['titulo']} ({f['ano']}) | {f['genero']} | "
          f"{utils.formatar_moeda(f['preco_diaria'])}/dia | "
          f"Disponíveis: {f['copias_disponiveis']}/{f['copias_total']}")


def listar_filmes(apenas_disponiveis=False):
    utils.titulo("CATÁLOGO DE FILMES")
    lista = [f for f in filmes if f["copias_disponiveis"] > 0] if apenas_disponiveis else filmes
    if not lista:
        print("Nenhum filme encontrado.")
        return False
    for f in lista:
        _imprimir_filme(f)
    return True


def consultar_filme():
    utils.titulo("CONSULTAR FILME")
    filme = buscar_por_id(utils.ler_inteiro("ID do filme: ", minimo=1))
    if not filme:
        print("Filme não encontrado.")
        return
    _imprimir_filme(filme)


def alterar_filme():
    utils.titulo("ALTERAR FILME")
    filme = buscar_por_id(utils.ler_inteiro("ID do filme: ", minimo=1))
    if not filme:
        print("Filme não encontrado.")
        return
    print("(Deixe em branco para manter o valor atual)")
    titulo = utils.ler_texto(f"Título [{filme['titulo']}]: ", obrigatorio=False)
    if titulo:
        filme["titulo"] = titulo
    genero = utils.ler_texto(f"Gênero [{filme['genero']}]: ", obrigatorio=False)
    if genero:
        filme["genero"] = genero
    if utils.confirmar("Deseja alterar o preço da diária?"):
        filme["preco_diaria"] = utils.ler_decimal("Novo preço (R$): ")
    if utils.confirmar("Deseja alterar a quantidade de cópias?"):
        alugadas = filme["copias_total"] - filme["copias_disponiveis"]
        # Regra: o total não pode ser menor que as cópias atualmente alugadas
        novo_total = utils.ler_inteiro(f"Nova quantidade (mínimo {max(alugadas, 1)}): ",
                                       minimo=max(alugadas, 1))
        filme["copias_total"] = novo_total
        filme["copias_disponiveis"] = novo_total - alugadas
    print("\nFilme alterado com sucesso!")


def excluir_filme():
    utils.titulo("EXCLUIR FILME")
    filme = buscar_por_id(utils.ler_inteiro("ID do filme: ", minimo=1))
    if not filme:
        print("Filme não encontrado.")
        return
    # [PARTE 4] Regra de negócio: não excluir filme com cópia alugada
    if filme["copias_disponiveis"] < filme["copias_total"]:
        print("Não é possível excluir: há cópias deste filme alugadas.")
        return
    # [FIM PARTE 4]
    if utils.confirmar(f"Confirma a exclusão de '{filme['titulo']}'?"):
        filmes.remove(filme)
        print("Filme excluído com sucesso!")
    else:
        print("Operação cancelada.")


def menu_filmes():
    while True:
        utils.titulo("GERENCIAR FILMES")
        print("1 - Cadastrar filme")
        print("2 - Listar filmes")
        print("3 - Consultar filme")
        print("4 - Alterar filme")
        print("5 - Excluir filme")
        print("0 - Voltar")
        utils.linha()
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "1":
            cadastrar_filme()
        elif opcao == "2":
            listar_filmes()
        elif opcao == "3":
            consultar_filme()
        elif opcao == "4":
            alterar_filme()
        elif opcao == "5":
            excluir_filme()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
        if opcao != "0":
            utils.pausar()
