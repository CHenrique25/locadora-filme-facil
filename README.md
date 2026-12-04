#  Locadora Filme Fácil — Sistema de Gerenciamento

Sistema de terminal em Python para gerenciar uma locadora de filmes: cadastro de clientes e filmes, aluguel e devolução com cálculo de valor e multa, e relatórios gerenciais.

##  Objetivos
- Resolver um problema real de negócio (controle de acervo e locações) com Python puro.
- Aplicar funções, módulos, validações e regras de negócio.
- Praticar desenvolvimento colaborativo com Git (branches, commits e Pull Requests).

##  Funcionalidades
| Módulo | O que faz |
|---|---|
| **Clientes (CRUD)** | Cadastrar, listar, consultar, alterar e excluir clientes |
| **Filmes (CRUD)** | Cadastrar, listar, consultar, alterar e excluir filmes |
| **Alugar** | Registra locação, calcula valor e baixa uma cópia do estoque |
| **Devolver** | Registra devolução, calcula multa por atraso e repõe a cópia |
| **Relatórios** | Filmes disponíveis, locações ativas, histórico, faturamento e mais alugados |

##  Regras de negócio
- CPF validado (dígitos verificadores) e **único** por cliente.
- Ano do filme, preço e quantidade de cópias são validados.
- Só é possível alugar se houver **cópia disponível**.
- Cada cliente pode ter no máximo **3 filmes alugados** ao mesmo tempo.
- Um cliente não pode alugar o mesmo filme duas vezes simultaneamente.
- Prazo de locação: de **1 a 30 dias**; valor = diária × dias.
- Multa de **R$ 2,50 por dia de atraso** (informado na devolução).
- **Não é possível excluir** cliente com filme alugado nem filme com cópia alugada.
- Ao alterar o total de cópias, ele não pode ser menor que o número de cópias alugadas.

##  Como executar
Requisito: Python 3.8+ (sem bibliotecas externas).

```bash
git clone <URL-DO-REPOSITORIO>
cd locadora_facil
python app.py        # no Linux/Mac, se necessário: python3 app.py
```

##  Organização do código
```
locadora_facil/
├── app.py          # ponto de entrada e menu principal
├── utils.py        # interface (títulos, linhas), leitura validada e validação de CPF
├── clientes.py     # CRUD de clientes
├── filmes.py       # CRUD de filmes
├── locacoes.py     # regra de negócio: alugar e devolver
├── relatorios.py   # relatórios gerenciais
└── README.md
```
- **Armazenamento:** apenas em memória, com listas de dicionários (`clientes`, `filmes`, `locacoes`). Os dados são perdidos ao encerrar o programa.
- **Dependências entre módulos:** `app` → todos; `locacoes` → `clientes`, `filmes`, `utils`; `relatorios` → `locacoes`, `clientes`, `filmes`.

##  Uso de IA
Os prompts usados no desenvolvimento estão documentados em `PLANO_GIT_E_PROMPTS.md`.

##  Autor
Cláudio Henrique de Lima Batista Martins — PROJETO AVALIATIVO – CODING  / Curso — UNINASSAU
