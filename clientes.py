"""CRUD de Clientes (dados em memória, em lista)."""
import utils

clientes = []
_proximo_id = 1


def buscar_por_id(id_cliente):
    for cliente in clientes:
        if cliente["id"] == id_cliente:
            return cliente
    return None


def buscar_por_cpf(cpf):
    for cliente in clientes:
        if cliente["cpf"] == cpf:
            return cliente
    return None


def _ler_cpf_valido(cpf_atual=None):
    while True:
        cpf = utils.somente_digitos(utils.ler_texto("CPF (somente números): "))
        if not utils.validar_cpf(cpf):
            print("CPF inválido.")
            continue
        existente = buscar_por_cpf(cpf)
        if existente and cpf != cpf_atual:
            print("Já existe um cliente com este CPF.")
            continue
        return cpf


def cadastrar_cliente():
    global _proximo_id
    utils.titulo("CADASTRAR CLIENTE")
    nome = utils.ler_texto("Nome: ")
    cpf = _ler_cpf_valido()
    telefone = utils.ler_texto("Telefone: ")
    clientes.append({"id": _proximo_id, "nome": nome, "cpf": cpf, "telefone": telefone})
    print(f"\nCliente cadastrado com sucesso! (ID {_proximo_id})")
    _proximo_id += 1


def listar_clientes():
    utils.titulo("LISTA DE CLIENTES")
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return
    for c in clientes:
        print(f"ID {c['id']} | {c['nome']} | CPF {utils.formatar_cpf(c['cpf'])} | Tel {c['telefone']}")


def consultar_cliente():
    utils.titulo("CONSULTAR CLIENTE")
    cliente = buscar_por_id(utils.ler_inteiro("ID do cliente: ", minimo=1))
    if not cliente:
        print("Cliente não encontrado.")
        return
    print(f"\nID:       {cliente['id']}")
    print(f"Nome:     {cliente['nome']}")
    print(f"CPF:      {utils.formatar_cpf(cliente['cpf'])}")
    print(f"Telefone: {cliente['telefone']}")


def alterar_cliente():
    utils.titulo("ALTERAR CLIENTE")
    cliente = buscar_por_id(utils.ler_inteiro("ID do cliente: ", minimo=1))
    if not cliente:
        print("Cliente não encontrado.")
        return
    print("(Deixe em branco para manter o valor atual)")
    nome = utils.ler_texto(f"Nome [{cliente['nome']}]: ", obrigatorio=False)
    if nome:
        cliente["nome"] = nome
    if utils.confirmar("Deseja alterar o CPF?"):
        cliente["cpf"] = _ler_cpf_valido(cpf_atual=cliente["cpf"])
    telefone = utils.ler_texto(f"Telefone [{cliente['telefone']}]: ", obrigatorio=False)
    if telefone:
        cliente["telefone"] = telefone
    print("\nCliente alterado com sucesso!")


def excluir_cliente():
    utils.titulo("EXCLUIR CLIENTE")
    cliente = buscar_por_id(utils.ler_inteiro("ID do cliente: ", minimo=1))
    if not cliente:
        print("Cliente não encontrado.")
        return
    # [PARTE 4] Regra de negócio: não excluir cliente com locação ativa
    import locacoes  # importação tardia evita dependência circular
    if locacoes.cliente_tem_locacao_ativa(cliente["id"]):
        print("Não é possível excluir: o cliente possui filme(s) alugado(s).")
        return
    # [FIM PARTE 4]
    if utils.confirmar(f"Confirma a exclusão de {cliente['nome']}?"):
        clientes.remove(cliente)
        print("Cliente excluído com sucesso!")
    else:
        print("Operação cancelada.")


def menu_clientes():
    while True:
        utils.titulo("GERENCIAR CLIENTES")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Consultar cliente")
        print("4 - Alterar cliente")
        print("5 - Excluir cliente")
        print("0 - Voltar")
        utils.linha()
        opcao = input("Digite a opção desejada: ").strip()
        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            consultar_cliente()
        elif opcao == "4":
            alterar_cliente()
        elif opcao == "5":
            excluir_cliente()
        elif opcao == "0":
            break
        else:
            print("Opção inválida!")
        if opcao != "0":
            utils.pausar()
