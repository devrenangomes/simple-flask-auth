# 🔐 Simple Flask Auth

API RESTful de autenticação e gerenciamento de usuários construída com **Flask**, **MySQL** e **Docker**. Implementa sessões com Flask-Login, criptografia de senhas com bcrypt e controle de acesso por roles (`admin` / `user`).

---

## 🚀 Tecnologias

| Tecnologia | Descrição |
|---|---|
| [Flask](https://flask.palletsprojects.com/) | Framework web Python |
| [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) | ORM para banco de dados |
| [Flask-Login](https://flask-login.readthedocs.io/) | Gerenciamento de sessões |
| [bcrypt](https://pypi.org/project/bcrypt/) | Criptografia de senhas |
| [PyMySQL](https://pypi.org/project/pymysql/) | Driver de conexão com MySQL |
| [MySQL](https://www.mysql.com/) | Banco de dados relacional |
| [Docker](https://www.docker.com/) | Containerização do banco de dados |

---

## 📁 Estrutura do Projeto

```
simple-flask-auth/
├── app.py                 # Aplicação principal e rotas
├── database.py            # Instância do SQLAlchemy
├── docker-compose.yml     # Configuração do container MySQL
├── requirements.txt       # Dependências do projeto
└── models/
    └── user.py            # Model de usuário
```

---

## ⚙️ Configuração e Instalação

### Pré-requisitos
- Python 3.10+
- Docker Desktop instalado e em execução

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd simple-flask-auth
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Suba o banco de dados com Docker

```bash
docker compose up -d
```

Isso irá iniciar um container MySQL com as seguintes configurações:

| Campo | Valor |
|---|---|
| Host | `127.0.0.1` |
| Porta | `3306` |
| Database | `flask-crud` |
| Usuário | `admin` |
| Senha | `admin123` |

### 5. Crie as tabelas no banco

Com o servidor parado, execute no terminal Python:

```python
from app import app, db
with app.app_context():
    db.create_all()
```

### 6. Inicie o servidor

```bash
python app.py
```

O servidor estará disponível em `http://127.0.0.1:5000`.

---

## 🗂️ Endpoints da API

Todas as requests e responses utilizam o formato **JSON**.

### Autenticação

| Método | Rota | Descrição | Auth |
|---|---|---|---|
| `POST` | `/login` | Autentica o usuário e inicia a sessão | ❌ |
| `GET` | `/logout` | Encerra a sessão do usuário autenticado | ✅ |

#### `POST /login`
```json
// Request Body
{
  "username": "user",
  "password": "senha123"
}

// Response 200
{ "message": "Autenticação realizada com sucesso" }

// Response 400
{ "message": "credenciais inválidas" }
```

---

### Usuários (CRUD)

| Método | Rota | Descrição | Auth | Role |
|---|---|---|---|---|
| `POST` | `/user` | Cria um novo usuário | ❌ | — |
| `GET` | `/user/<id>` | Retorna dados de um usuário | ✅ | qualquer |
| `PUT` | `/user/<id>` | Atualiza a senha do usuário | ✅ | próprio usuário ou admin |
| `DELETE` | `/user/<id>` | Deleta um usuário | ✅ | admin |

#### `POST /user`
```json
// Request Body
{
  "username": "user",
  "password": "senha123"
}

// Response 200
{ "message": "usuário cadastrado com sucesso" }

// Response 401
{ "message": "dados inválidos" }
```

#### `GET /user/<id>`
```json
// Response 200
{ "username": "user" }

// Response 404
{ "message": "usuário não encontrado." }
```

#### `PUT /user/<id>`
```json
// Request Body
{ "password": "novaSenha456" }

// Response 200
{ "message": "usuário atualizado com sucesso" }

// Response 403 (tentando atualizar outro usuário sem ser admin)
{ "message": "operação não permitida" }
```

#### `DELETE /user/<id>`
```json
// Response 200
{ "message": "usuário deletado com sucesso" }

// Response 403 (tentando deletar a si mesmo)
{ "message": "deleção não permitida" }
```

---

## 🔒 Sistema de Roles

O projeto possui dois níveis de acesso:

| Role | Permissões |
|---|---|
| `user` (padrão) | Pode ler dados e atualizar **apenas a própria senha** |
| `admin` | Pode atualizar senha de qualquer usuário e **deletar usuários** |

> A role é definida no banco de dados. Por padrão, todo usuário criado recebe a role `user`.

---

## 🐋 Docker

O banco de dados MySQL é gerenciado via Docker Compose com um volume persistente nomeado (`mysql_data`), garantindo que os dados não sejam perdidos ao reiniciar o container.

```bash
# Subir o container
docker compose up -d

# Parar o container
docker compose down

# Ver logs do container
docker compose logs -f db
```

---

## ⚠️ Observações

- As senhas são armazenadas com hash **bcrypt** — nunca em texto puro.
- A `SECRET_KEY` em `app.py` deve ser substituída por uma chave segura em produção.
- As credenciais do banco em `docker-compose.yml` são apenas para desenvolvimento local.
