# Sistema de Controle de Ferramentas
# Projeto Final TBDES

Aplicação de linha de comando (CLI) desenvolvida em **Python** e **PostgreSQL** para gerenciar o inventário, a localização atual (Oficina, Box, Maletas), o estado de conservação (`Padrao` ou `Danificada`) e o histórico de movimentações das ferramentas de uma oficina de competição.

## Funcionalidades

* **Inventário:** Listagem completa de ferramentas ou filtragem por local específico (Oficina, Caixas de Ferramentas, Box de Competição) e por estado de conservação (`Padrao` ou `Danificada`).

* **Rastreabilidade:** Transferência de ferramentas entre locais com registro automático de origem, destino, data/hora e responsável pela movimentação em transação única.

* **Controle de Conservação:** Atualização rápida do estado das ferramentas para identificação de equipamentos que necessitam de manutenção ou reposição.

* **Cadastro Dinâmico:** Inclusão de novos locais de armazenamento e novas ferramentas (com registro automático no histórico).

* **Consulta de Histórico:** Consulta completa ou por ferramenta de todas as movimentações realizadas.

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

## Pré-requisitos

Para executar o projeto localmente, certifique-se de ter instalados:

* **Python 3.10** ou superior - usado 3.15.2

* **PostgreSQL** - usado 18.7 (com o serviço ativo e o utilitário `psql` acessível no terminal)

* **Git** usado 2.56.1

O sistema operacional recomendado, no qual o projeto foi desenvolvido, é o Windows 11.

## Passo a Passo para Instalação e Execução

### 1. Clonar o repositório

```
git clone https://github.com/aliciagardinal-hub/oficina-ferramentas
cd oficina-ferramentas

```

### 2. Criar e ativar o ambiente virtual (`venv`)

  ```
  python -m venv venv
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
  .\venv\Scripts\Activate.ps1
  
  ```
  
### 3. Instalar as dependências

```
pip install -r requirements.txt

```

*(Caso o `requirements.txt` ainda não tenha sido gerado, instale diretamente via `pip install psycopg2-binary python-dotenv`).*

### 4. Configurar as variáveis de ambiente (`.env`)

O arquivo `.env` contém credenciais como a senha do PostgreSQL e não estão no repositório. Crie uma cópia do arquivo de exemplo e preencha com sua senha local:

  ```
  copy .env.example .env
  
  ```

Abra o arquivo `.env` gerado, no bloco de notas por exemplo.

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=oficina_bd
DB_USER=postgres
DB_PASSWORD=sua_senha_local_do_postgres

```

Substitua sua_senha_local_do_postgres pela senha definida durante a instalação do PostgreSQL.

### 5. Criar o banco de dados e executar os scripts SQL

No terminal, crie o banco `oficina_bd` e execute os scripts de estrutura e carga inicial:

```
psql -U postgres -c "CREATE DATABASE oficina_bd;"
psql -U postgres -d oficina_bd -f sql/01_tabelas.sql
psql -U postgres -d oficina_bd -f sql/02_dados.sql

```

*(Caso o comando psql não seja reconhecido, utilize o caminho completo do executável psql.exe, localizado na pasta bin da instalação do PostgreSQL).*

Exemplo de caminho no Windows:

```

& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -c "CREATE DATABASE oficina_bd;"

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
  git commit -m "Descreva a alteracao"
  git push
  ```

### 2. Alterações feitas no GitHub por você ou outros colaboradores
Baixe a versão mais recente do repositório:

```bash
git pull
```

Em seguida, execute o procedimento correspondente aos arquivos atualizados:
- **Mudanças em `src/`:** rode `python -m src.main`.
- **Mudanças em `sql/`:** reaplique `01_tabelas.sql` e `02_dados.sql` via `psql` antes de executar o sistema.
- **Mudanças em `requirements.txt`:** atualize o ambiente virtual com `pip install -r requirements.txt`.
