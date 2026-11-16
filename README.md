# Sistema de Controle de Ferramentas — Projeto SAE

Aplicação de linha de comando (CLI) desenvolvida em **Python** e **PostgreSQL** para gerenciar o inventário, a localização física, o estado de conservação (`Padrao` ou `Danificada`) e o histórico de movimentações das ferramentas de uma oficina de projeto SAE (Baja / Fórmula).

## Funcionalidades

* **Inventário Geral e Filtrado:** Listagem completa de ferramentas ou filtragem por local específico (Oficina, Caixas de Ferramentas, Box de Competição) e por estado de conservação (`Padrao` ou `Danificada`).

* **Rastreabilidade e Movimentação:** Transferência de ferramentas entre locais com registro automático de origem, destino, data/hora e responsável pela movimentação em transação única.

* **Controle de Conservação:** Atualização rápida do estado das ferramentas para identificação de equipamentos que necessitam de manutenção ou reposição.

* **Cadastro Dinâmico:** Inclusão de novos locais de armazenamento e novas ferramentas (com registro automático de entrada inicial no histórico).

* **Auditoria de Histórico:** Consulta completa ou por ferramenta de todas as movimentações realizadas.

## Estrutura do Projeto

```
oficina-ferramentas/
├── sql/
│   ├── 01_tabelas.sql      # Criação das tabelas, restrições e índices
│   └── 02_dados.sql        # Dados iniciais para testes (locais, ferramentas e histórico)
├── src/
│   ├── database.py        # Gerenciamento de conexão com o PostgreSQL via .env
│   ├── repository.py      # Camada de acesso a dados, consultas SQL e transações
│   └── main.py            # Interface de menu interativo (CLI)
├── .env.example           # Modelo de variáveis de ambiente
├── .gitignore             # Arquivos ignorados pelo Git (.env, venv, __pycache__)
├── requirements.txt       # Dependências Python do projeto
└── README.md              # Documentação e guia de instalação

```

## Modelo Relacional

* **`local`**: Armazena os pontos físicos onde as ferramentas podem estar (`id_local`, `nome_local`).

* **`ferramenta`**: Cadastro dos equipamentos (`id_ferramenta`, `nome`, `categoria`, `estado`, `id_local`).

* **`historico_movimentacao`**: Log de auditoria de todas as transferências (`id_movimentacao`, `id_ferramenta`, `id_local_origem`, `id_local_destino`, `data_movimentacao`, `responsavel`).

## Pré-requisitos

Para executar o projeto localmente, certifique-se de ter instalados:

* **Python 3.10** ou superior - usado 3.15.2

* **PostgreSQL** - usado 18.7 (com o serviço ativo e o utilitário `psql` acessível no terminal)

* **Git** usado 2.56.1

## Passo a Passo para Instalação e Execução

### 1. Clonar o repositório

```
git clone https://github.com/aliciagardinal-hub/oficina-ferramentas
cd oficina-ferramentas

```

### 2. Criar e ativar o ambiente virtual (`venv`)

* **No Windows (CMD / PowerShell):**

  ```
  python -m venv venv
  venv\Scripts\activate
  
  ```

* **No Linux / macOS:**

  ```
  python3 -m venv venv
  source venv/bin/activate
  
  ```

### 3. Instalar as dependências

```
pip install -r requirements.txt

```

*(Caso o `requirements.txt` ainda não tenha sido gerado, instale diretamente via `pip install psycopg2-binary python-dotenv`).*

### 4. Configurar as variáveis de ambiente (`.env`)

O arquivo `.env` contém credenciais locais e não é versionado no GitHub. Crie uma cópia do arquivo de exemplo e preencha com a senha do seu PostgreSQL local:

* **No Windows:**

  ```
  copy .env.example .env
  
  ```

* **No Linux / macOS:**

  ```
  cp .env.example .env
  
  ```

Abra o arquivo `.env` gerado, no bloco de notas por exemplo, e ajuste os valores conforme o seu ambiente:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=oficina_bd
DB_USER=postgres
DB_PASSWORD=sua_senha_local_do_postgres

```

### 5. Criar o banco de dados e executar os scripts SQL

No terminal, crie o banco `oficina_bd` e execute os scripts de estrutura e carga inicial:

```
psql -U postgres -c "CREATE DATABASE oficina_bd;"
psql -U postgres -d oficina_bd -f sql/01_tabelas.sql
psql -U postgres -d oficina_bd -f sql/02_dados.sql

```

### 6. Executar a aplicação

Com o ambiente virtual `(venv)` ativado na raiz do projeto, inicie o menu interativo:

```
python -m src.main

```

Para encerrar o sistema a qualquer momento pelo menu principal, digite **`0`** e pressione **`Enter`**.

---

## Testes após Alterações

Para manter o código sincronizado entre a equipe e validar modificações antes ou depois de enviá-las ao repositório:

### 1. Alterações feitas localmente (no computador)
- **Código Python (`src/`):** salve o arquivo (`Ctrl + S`), encerre o programa caso esteja aberto (`0` ou `Ctrl + C`) e execute novamente:
  ```bash
  python -m src.main
  ```
- **Scripts SQL (`sql/`):** reaplique os arquivos no PostgreSQL antes de rodar a aplicação:
  ```bash
  psql -U postgres -d oficina_bd -f sql/01_tabelas.sql
  psql -U postgres -d oficina_bd -f sql/02_dados.sql
  ```
- **Envio para o GitHub:** após validar o funcionamento localmente, registre e envie as mudanças:
  ```bash
  git add .
  git commit -m "Descreva brevemente a alteracao realizada"
  git push
  ```

### 2. Alterações feitas no GitHub (ou por outros colaboradores)
Antes de testar ou continuar editando no seu computador, baixe a versão mais recente do repositório:

```bash
git pull
```

Em seguida, execute o procedimento correspondente aos arquivos atualizados:
- **Mudanças em `src/`:** rode `python -m src.main`.
- **Mudanças em `sql/`:** reaplique `01_schema.sql` e `02_seed.sql` via `psql` antes de executar o sistema.
- **Mudanças em `requirements.txt`:** atualize o ambiente virtual com `pip install -r requirements.txt`.
