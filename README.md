# 🚀 Sistema de Tarefas - Backend API

API REST para gerenciamento de tarefas, desenvolvida com Flask e documentação automática via OpenAPI 3.

## 🛠️ Tecnologias

- **Python 3.13**
- **Flask** - Framework web minimalista
- **Flask-OpenAPI3** - Documentação automática da API
- **SQLAlchemy** - ORM para banco de dados
- **SQLite** - Banco de dados leve
- **Flask-CORS** - CORS para requisições cross-origin
- **Pydantic** - Validação de dados

## 📁 Estrutura do Projeto

```
tarefas-backend/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── model/                 # Modelos de dados
│   ├── __init__.py       # Configuração do SQLAlchemy
│   ├── base.py           # Classe base do modelo
│   └── tarefa.py         # Modelo da tarefa
├── schemas/              # Schemas Pydantic
│   ├── error.py          # Schema de erro
│   └── tarefa.py         # Schemas da tarefa
├── database/             # Banco de dados
│   └── db.sqlite3        # Arquivo SQLite
└── README.md             # Este arquivo
```

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.13+
- pip (gerenciador de pacotes Python)

### 1. Clone o repositório
```bash
git clone <url-do-repositorio-backend>
cd tarefas-backend
```

### 2. Crie e ative o ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Execute a aplicação
```bash
python app.py
```

### 5. Acesse a documentação
- **Swagger UI**: `http://127.0.0.1:5000/openapi`
- **ReDoc**: `http://127.0.0.1:5000/redoc`
- **RapiDoc**: `http://127.0.0.1:5000/rapidoc`

## 📚 API Endpoints

### 🏠 Documentação
- `GET /` - Redireciona para documentação OpenAPI
- `GET /openapi` - Swagger UI
- `GET /redoc` - ReDoc
- `GET /rapidoc` - RapiDoc

### 📝 Tarefas
- `POST /add_tarefa` - Criar nova tarefa
- `GET /tarefas` - Listar todas as tarefas
- `GET /tarefa?id={id}` - Buscar tarefa por ID
- `PUT /tarefa?id={id}` - Atualizar tarefa
- `DELETE /del_tarefa?id={id}` - Deletar tarefa

## 📊 Modelo de Dados

### Tarefa
```python
{
    "id": int,              # ID único (auto-incremento)
    "titulo": str,          # Título da tarefa (obrigatório)
    "descricao": str,       # Descrição detalhada (opcional)
    "prazo": date,          # Data limite (opcional)
    "prioridade": str,      # "baixa", "media" ou "alta"
    "status": str,          # "pendente", "concluida" ou "atrasada"
    "data_criacao": datetime # Data de criação (automática)
}
```

## 🔧 Exemplos de Uso

### Criar Nova Tarefa
```bash
curl -X POST "http://127.0.0.1:5000/add_tarefa" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Implementar API",
    "descricao": "Desenvolver endpoints para gerenciamento de tarefas",
    "prazo": "2024-12-31",
    "prioridade": "alta"
  }'
```

### Listar Todas as Tarefas
```bash
curl -X GET "http://127.0.0.1:5000/tarefas"
```

### Buscar Tarefa por ID
```bash
curl -X GET "http://127.0.0.1:5000/tarefa?id=1"
```

### Atualizar Tarefa
```bash
curl -X PUT "http://127.0.0.1:5000/tarefa?id=1" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "concluida",
    "prioridade": "baixa"
  }'
```

### Deletar Tarefa
```bash
curl -X DELETE "http://127.0.0.1:5000/del_tarefa?id=1"
```

## 🗄️ Banco de Dados

### SQLite
- **Arquivo**: `database/db.sqlite3`
- **Criação automática**: Na primeira execução
- **Migrações**: Automáticas via SQLAlchemy

### Estrutura da Tabela
```sql
CREATE TABLE tarefa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(255) NOT NULL,
    descricao TEXT,
    prazo DATE,
    prioridade VARCHAR(20) DEFAULT 'media',
    status VARCHAR(20) DEFAULT 'pendente',
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## 🔒 Validação de Dados

### Schemas Pydantic
- **TarefaCreateSchema**: Validação para criação
- **TarefaUpdateSchema**: Validação para atualização
- **TarefaResponseSchema**: Formato de resposta
- **ErrorSchema**: Formato de erro

### Validações Implementadas
- **Título**: Obrigatório, string não vazia
- **Prioridade**: Enum ("baixa", "media", "alta")
- **Status**: Enum ("pendente", "concluida", "atrasada")
- **Prazo**: Formato de data válido

## 🌐 CORS

A API está configurada para aceitar requisições de qualquer origem (`*`). Para produção, configure as origens específicas:

```python
CORS(app, origins=["http://localhost:3000", "https://meusite.com"])
```

## 🧪 Testes

### Executar Testes (quando implementados)
```bash
python -m pytest tests/
```

### Cobertura de Testes
```bash
python -m pytest --cov=app tests/
```

## 📝 Logs

### Configuração de Logs
```python
import logging
logging.basicConfig(level=logging.INFO)
```

### Logs Disponíveis
- **INFO**: Operações normais
- **ERROR**: Erros de validação e exceções
- **DEBUG**: Informações detalhadas (desenvolvimento)

## 🚀 Deploy

### Variáveis de Ambiente
```bash
export FLASK_ENV=production
export FLASK_DEBUG=False
export DATABASE_URL=sqlite:///database/db.sqlite3
```

### Docker (exemplo)
```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🔗 Links Relacionados

- **Frontend**: [Repositório do Frontend](<url-do-repositorio-frontend>)
- **Documentação**: `http://127.0.0.1:5000/openapi`
- **Flask**: https://flask.palletsprojects.com/
- **SQLAlchemy**: https://www.sqlalchemy.org/

---

**Desenvolvido com ❤️ usando Flask e Python**
