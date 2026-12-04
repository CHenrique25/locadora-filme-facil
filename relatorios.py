"""Relatórios gerenciais."""
import clientes
import filmes
import locacoes
import utils


def relatorio_locacoes_ativas():
    utils.titulo("LOCAÇÕES ATIVAS")
    locacoes.listar_locacoes_ativas()


def relatorio_historico():
    utils.titulo("HISTÓRICO DE LOCAÇÕES")
    if not locacoes.locacoes:
        print("Nenhuma locação registrada.")
        return
    for l in locacoes.locacoes:
        c = clientes.buscar_por_id(l["cliente_id"])
        f = filmes.buscar_por_id(l["filme_id"])
        print(f"#{l['id']} | {c['nome'] if c else '?'} | {f['titulo'] if f else '?'} | "
              f"{l['status']} | {utils.formatar_moeda(l['valor'] + l['multa'])}")


def relatorio_faturamento():
    utils.titulo("FATURAMENTO")
    devolvidas = [l for l in locacoes.locacoes if l["status"] == "DEVOLVIDA"]
    valor = sum(l["valor"] for l in devolvidas)
    multas = sum(l["multa"] for l in devolvidas)
    print(f"Locações concluídas: {len(devolvidas)}")
    print(f"Total em locações:   {utils.formatar_moeda(valor)}")
    print(f"Total em multas:     {utils.formatar_moeda(multas)}")
    print(f"Faturamento total:   {utils.formatar_moeda(valor + multas)}")


def relatorio_mais_alugados():
    utils.titulo("FILMES MAIS ALUGADOS")
    contagem = {}
    for l in locacoes.locacoes:
        contagem[l["filme_id"]] = contagem.get(l["filme_id"], 0) + 1
    if not contagem:
        print("Nenhuma locação registrada.")
        return
    ranking = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    for posicao, (id_filme, qtd) in enumerate(ranking, start=1):
        f = filmes.buscar_por_id(id_filme)
        print(f"{posicao}º - {f['titulo'] if f else '(excluído)'}: {qtd} locação(ões)")


def menu_relatorios():
    while True:
        utils.titulo("RELATÓRIOS")
        print("1 - Filmes disponíveis")
        print("2 - Locações ativas")
        print("3 - Histórico de locações")
        print("4 - Faturamento")
        print("5 - Filmes mais alugados")
        print("0 - Voltar")
        utils.linha()
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "1":
            filmes.listar_filmes(apenas_disponiveis=True)
        elif opcao == "2":
            relatorio_locacoes_ativas()
        elif opcao == "3":
            relatorio_historico()
        elif opcao == "4":
            relatorio_faturamento()
        elif opcao == "5":
            relatorio_mais_alugados()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
        if opcao != "0":
            utils.pausar()
