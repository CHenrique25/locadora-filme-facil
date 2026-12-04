"""Regra de negócio: alugar e devolver filmes."""
from datetime import date, timedelta

import clientes
import filmes
import utils

locacoes = []
_proximo_id = 1

LIMITE_LOCACOES_ATIVAS = 3  # máximo de filmes alugados por cliente
MAX_DIAS = 30               # prazo máximo de uma locação
MULTA_DIARIA = 2.50         # multa por dia de atraso


def cliente_tem_locacao_ativa(id_cliente):
    return any(l["cliente_id"] == id_cliente and l["status"] == "ATIVA" for l in locacoes)


def _qtd_ativas_do_cliente(id_cliente):
    return sum(1 for l in locacoes if l["cliente_id"] == id_cliente and l["status"] == "ATIVA")


def _fmt(data):
    return data.strftime("%d/%m/%Y")


def alugar_filme():
    utils.titulo("ALUGAR FILME")
    if not clientes.clientes:
        print("Cadastre ao menos um cliente antes de alugar.")
        return
    cliente = clientes.buscar_por_id(utils.ler_inteiro("ID do cliente: ", minimo=1))
    if not cliente:
        print("Cliente não encontrado.")
        return
    if _qtd_ativas_do_cliente(cliente["id"]) >= LIMITE_LOCACOES_ATIVAS:
        print(f"Limite de {LIMITE_LOCACOES_ATIVAS} filmes alugados por cliente atingido.")
        return

    if not filmes.listar_filmes(apenas_disponiveis=True):
        return
    filme = filmes.buscar_por_id(utils.ler_inteiro("\nID do filme: ", minimo=1))
    if not filme:
        print("Filme não encontrado.")
        return
    if filme["copias_disponiveis"] < 1:
        print("Não há cópias disponíveis deste filme.")
        return
    if any(l["cliente_id"] == cliente["id"] and l["filme_id"] == filme["id"]
           and l["status"] == "ATIVA" for l in locacoes):
        print("Este cliente já está com este filme alugado.")
        return

    dias = utils.ler_inteiro(f"Quantidade de dias (1 a {MAX_DIAS}): ", 1, MAX_DIAS)
    hoje = date.today()
    valor = filme["preco_diaria"] * dias

    global _proximo_id
    locacoes.append({
        "id": _proximo_id, "cliente_id": cliente["id"], "filme_id": filme["id"],
        "data_locacao": hoje, "data_prevista": hoje + timedelta(days=dias),
        "valor": valor, "multa": 0.0, "status": "ATIVA",
    })
    filme["copias_disponiveis"] -= 1
    print(f"\nLocação #{_proximo_id} realizada!")
    print(f"Cliente: {cliente['nome']} | Filme: {filme['titulo']}")
    print(f"Devolução prevista: {_fmt(hoje + timedelta(days=dias))}")
    print(f"Valor: {utils.formatar_moeda(valor)}")
    _proximo_id += 1


def listar_locacoes_ativas():
    ativas = [l for l in locacoes if l["status"] == "ATIVA"]
    if not ativas:
        print("Nenhuma locação ativa.")
        return False
    for l in ativas:
        c = clientes.buscar_por_id(l["cliente_id"])
        f = filmes.buscar_por_id(l["filme_id"])
        print(f"Locação #{l['id']} | {c['nome'] if c else '?'} | "
              f"{f['titulo'] if f else '?'} | Prevista: {_fmt(l['data_prevista'])}")
    return True


def devolver_filme():
    utils.titulo("DEVOLVER FILME")
    if not listar_locacoes_ativas():
        return
    id_loc = utils.ler_inteiro("\nNº da locação a devolver: ", minimo=1)
    locacao = next((l for l in locacoes if l["id"] == id_loc and l["status"] == "ATIVA"), None)
    if not locacao:
        print("Locação ativa não encontrada.")
        return
    atraso = utils.ler_inteiro("Dias de atraso (0 se no prazo): ", minimo=0)
    locacao["multa"] = atraso * MULTA_DIARIA
    locacao["status"] = "DEVOLVIDA"
    filme = filmes.buscar_por_id(locacao["filme_id"])
    if filme:
        filme["copias_disponiveis"] += 1
    print("\nDevolução registrada com sucesso!")
    if atraso > 0:
        print(f"Multa por {atraso} dia(s) de atraso: {utils.formatar_moeda(locacao['multa'])}")
    print(f"Total da locação: {utils.formatar_moeda(locacao['valor'] + locacao['multa'])}")


def menu_alugar():
    alugar_filme()
    utils.pausar()


def menu_devolver():
    devolver_filme()
    utils.pausar()
