"""Funções utilitárias: interface de terminal, leitura de dados e validações."""

LARGURA = 44


def linha(caractere="="):
    print(caractere * LARGURA)


def cabecalho_principal():
    print()
    linha()
    print("LOCADORA FILME FÁCIL".center(LARGURA))
    print("Sistema de Gerenciamento".center(LARGURA))
    linha()


def titulo(texto):
    print()
    linha()
    print(texto.center(LARGURA))
    linha()


def pausar():
    input("\nPressione ENTER para continuar...")


def ler_texto(mensagem, obrigatorio=True):
    """Lê um texto. Se obrigatorio=False, aceita vazio (útil na alteração)."""
    while True:
        valor = input(mensagem).strip()
        if valor or not obrigatorio:
            return valor
        print("Campo obrigatório. Tente novamente.")


def ler_inteiro(mensagem, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensagem).strip())
        except ValueError:
            print("Digite um número inteiro válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"O valor mínimo é {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"O valor máximo é {maximo}.")
        else:
            return valor


def ler_decimal(mensagem, minimo=0.01):
    while True:
        try:
            valor = float(input(mensagem).strip().replace(",", "."))
        except ValueError:
            print("Digite um valor numérico válido (ex.: 6,50).")
            continue
        if valor < minimo:
            print(f"O valor mínimo é {minimo:.2f}.")
        else:
            return valor


def confirmar(mensagem):
    return input(f"{mensagem} (s/n): ").strip().lower() == "s"


def formatar_moeda(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def somente_digitos(texto):
    return "".join(c for c in texto if c.isdigit())


def validar_cpf(cpf):
    """Valida CPF (11 dígitos + dígitos verificadores)."""
    cpf = somente_digitos(cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for tamanho in (9, 10):
        soma = sum(int(cpf[i]) * (tamanho + 1 - i) for i in range(tamanho))
        digito = (soma * 10 % 11) % 10
        if digito != int(cpf[tamanho]):
            return False
    return True


def formatar_cpf(cpf):
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
