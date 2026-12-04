# Plano de Desenvolvimento e Uso de IA

## 1. Organização do desenvolvimento (Git)

O projeto foi desenvolvido em partes. Cada parte foi feita em uma **branch própria**, com commits e um **Pull Request** integrado à `main`.

| Parte | Branch | O que foi feito |
|---|---|---|
| 1 | `feat/estrutura-base` | Menu principal e funções utilitárias (`utils.py`) |
| 2 | `feat/crud-clientes` | CRUD de clientes (`clientes.py`) |
| 3 | `feat/crud-filmes` | CRUD de filmes (`filmes.py`) |
| 4 | `feat/locacoes` | Regra de negócio: alugar e devolver (`locacoes.py`) |
| 5 | `feat/relatorios` | Relatórios (`relatorios.py`) |
| 6 | `docs/readme-e-roteiro` | README, plano e roteiro do vídeo |

---

## 2. Prompts utilizados com IA

### Prompt 1: Estrutura base e menu principal

**Prompt:**
> "Estou criando um sistema de locadora de filmes em Python, que funciona só no terminal (input e print) e guarda os dados em listas na memória. Crie um menu principal em loop com as opções: Gerenciar Clientes, Gerenciar Filmes, Alugar Filme, Devolver Filme, Relatórios e Sair. Crie também um arquivo de funções auxiliares para ler textos e números com validação e para validar CPF."

**Objetivo:** montar a base do sistema (menu e funções reutilizáveis) antes de criar as funcionalidades.

**Resultado:** a IA gerou o `app.py` com o menu em loop e o `utils.py` com leitura validada, que repete a pergunta até o usuário digitar um dado correto, e a validação de CPF. Eu ajustei os textos para o tema de locadora.

---

### Prompt 2: CRUDs de Clientes e Filmes

**Prompt:**
> "Crie dois módulos com CRUD completo, `clientes.py` e `filmes.py`, usando listas de dicionários na memória. Cliente: id, nome, CPF e telefone, com CPF válido e que não se repita. Filme: id, título, gênero, ano, preço da diária e quantidade de cópias. O ID deve ser automático e cada módulo deve ter um submenu com cadastrar, listar, consultar, alterar e excluir."

**Objetivo:** implementar as duas entidades principais do sistema com validações.

**Resultado:** a IA entregou os dois módulos com submenu. Testei CPF inválido, CPF repetido e a alteração de dados, e pedi uma melhoria: na alteração, apertar ENTER mantém o valor atual.

---

### Prompt 3: Regra de negócio (alugar e devolver)

**Prompt:**
> "Crie o módulo `locacoes.py` com a regra de negócio da locadora. Ao alugar: o cliente precisa existir, o filme precisa ter cópia disponível, cada cliente pode ter no máximo 3 filmes alugados, o prazo vai de 1 a 30 dias e o valor é a diária vezes os dias. Ao devolver: pergunte os dias de atraso, cobre multa por dia de atraso e devolva a cópia ao estoque. Também impeça excluir cliente ou filme que esteja em uma locação ativa."

**Objetivo:** implementar a regra central do sistema, ligando clientes e filmes.

**Resultado:** a IA criou as funções de alugar e devolver, com controle de estoque e cálculo de valor e multa. Testei o fluxo completo: aluguel de 3 dias (R$ 19,50), tentativa de alugar sem cópia, exclusão bloqueada e devolução com 2 dias de atraso (multa de R$ 5,00).