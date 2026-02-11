# 🎯 Vibe Coding - Padrões de Boas Práticas

> **Filosofia**: Arquitetura limpa, código manutenível, decisões documentadas.

## 📚 Índice

1. [Princípios Fundamentais](#princípios-fundamentais)
2. [Arquitetura Limpa](#arquitetura-limpa)
3. [Nomenclatura](#nomenclatura)
4. [Estrutura de Pastas](#estrutura-de-pastas)
5. [Padrões de Código](#padrões-de-código)
6. [Tratamento de Erros](#tratamento-de-erros)
7. [Logging](#logging)
8. [Documentação](#documentação)
9. [Testes](#testes)
10. [Performance](#performance)

---

## 🎨 Princípios Fundamentais

### 1. SOLID

```python
# ✅ Single Responsibility - Uma classe, uma responsabilidade
class UserRepository:
    """Apenas gerencia persistência de usuários"""
    def save(self, user): pass
    def find_by_id(self, id): pass

class UserValidator:
    """Apenas valida dados de usuários"""
    def validate_email(self, email): pass
    def validate_age(self, age): pass

# ❌ Múltiplas responsabilidades
class UserManager:
    def save_user(self, user): pass
    def validate_email(self, email): pass
    def send_welcome_email(self, user): pass
    def generate_report(self): pass
```

### 2. DRY (Don't Repeat Yourself)

```python
# ✅ Extrair lógica comum
def validate_input(value, field_name, min_length=3):
    if not value or len(value) < min_length:
        raise ValueError(f"{field_name} inválido")
    return value.strip()

name = validate_input(data.get("name"), "Nome", 3)
email = validate_input(data.get("email"), "Email", 5)

# ❌ Repetição
if not data.get("name") or len(data.get("name")) < 3:
    raise ValueError("Nome inválido")
name = data.get("name").strip()

if not data.get("email") or len(data.get("email")) < 5:
    raise ValueError("Email inválido")
email = data.get("email").strip()
```

### 3. KISS (Keep It Simple, Stupid)

```python
# ✅ Simples e direto
def is_adult(age):
    return age >= 18

# ❌ Complexidade desnecessária
def is_adult(age):
    if age >= 18:
        return True
    else:
        return False
```

### 4. YAGNI (You Aren't Gonna Need It)

```python
# ✅ Implemente apenas o necessário agora
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

# ❌ Features "para o futuro"
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.avatar = None  # Talvez precisemos no futuro
        self.preferences = {}  # Pode ser útil algum dia
        self.social_links = []  # Quem sabe...
```

---

## 🏗️ Arquitetura Limpa

### Camadas de Separação

```
┌─────────────────────────────────────────┐
│         PRESENTATION LAYER              │
│    (API, CLI, UI - entrada/saída)       │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│         APPLICATION LAYER               │
│    (Use Cases, Orquestração)            │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│         DOMAIN LAYER                    │
│    (Regras de Negócio, Entidades)       │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│         INFRASTRUCTURE LAYER            │
│    (DB, APIs, Filesystem, External)     │
└─────────────────────────────────────────┘
```

### Exemplo Prático

```python
# ═══════════════════════════════════════════════════════
# DOMAIN LAYER - Regras de negócio puras
# ═══════════════════════════════════════════════════════

class User:
    """Entidade de domínio - sem dependências externas"""
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
    
    def is_valid(self) -> bool:
        """Regra de negócio"""
        return bool(self.name and self.email and "@" in self.email)


# ═══════════════════════════════════════════════════════
# APPLICATION LAYER - Casos de uso
# ═══════════════════════════════════════════════════════

class CreateUserUseCase:
    """Orquestra a criação de usuário"""
    def __init__(self, user_repo, email_service, logger):
        self.user_repo = user_repo
        self.email_service = email_service
        self.logger = logger
    
    def execute(self, name: str, email: str) -> User:
        # 1. Criar entidade
        user = User(name, email)
        
        # 2. Validar
        if not user.is_valid():
            raise ValueError("Dados inválidos")
        
        # 3. Persistir
        saved_user = self.user_repo.save(user)
        
        # 4. Efeitos colaterais
        self.email_service.send_welcome(user.email)
        self.logger.info(f"Usuário criado: {user.email}")
        
        return saved_user


# ═══════════════════════════════════════════════════════
# INFRASTRUCTURE LAYER - Implementações concretas
# ═══════════════════════════════════════════════════════

class PostgresUserRepository:
    """Implementação específica de persistência"""
    def save(self, user: User) -> User:
        # Código específico do Postgres
        pass

class SMTPEmailService:
    """Implementação específica de email"""
    def send_welcome(self, email: str):
        # Código específico do SMTP
        pass


# ═══════════════════════════════════════════════════════
# PRESENTATION LAYER - Interface com usuário
# ═══════════════════════════════════════════════════════

from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.post("/users")
def create_user_endpoint(name: str, email: str):
    """API endpoint - apenas recebe e devolve dados"""
    try:
        use_case = CreateUserUseCase(
            user_repo=PostgresUserRepository(),
            email_service=SMTPEmailService(),
            logger=Logger()
        )
        user = use_case.execute(name, email)
        return {"id": user.id, "name": user.name}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### Dependency Injection

```python
# ✅ Injeção de dependências - testável e flexível
class OrderService:
    def __init__(self, payment_gateway, email_service, logger):
        self.payment = payment_gateway
        self.email = email_service
        self.logger = logger
    
    def process_order(self, order):
        self.payment.charge(order.total)
        self.email.send_confirmation(order.customer_email)
        self.logger.info(f"Order {order.id} processed")

# Uso
service = OrderService(
    payment_gateway=StripeGateway(),
    email_service=SendGridService(),
    logger=CloudLogger()
)

# ❌ Dependências hard-coded - difícil testar
class OrderService:
    def __init__(self):
        self.payment = StripeGateway()  # Acoplado!
        self.email = SendGridService()  # Acoplado!
    
    def process_order(self, order):
        self.payment.charge(order.total)
```

---

## 🏷️ Nomenclatura

### Variáveis e Funções

```python
# ✅ FAÇA - Descritivo e claro
user_email = "user@example.com"
total_items_in_cart = 5
is_premium_user = True
has_valid_subscription = check_subscription(user_id)

def calculate_total_price(items, discount_percentage):
    """Calcula preço total com desconto"""
    pass

def send_welcome_email_to_new_user(user):
    """Envia email de boas-vindas"""
    pass

# ❌ NÃO FAÇA - Abreviações obscuras
usr_eml = "user@example.com"
tot_itms = 5
flg = True

def calc(i, d):
    pass

def snd_eml(u):
    pass
```

### Classes

```python
# ✅ FAÇA - Substantivos, CamelCase
class UserRepository:
    pass

class PaymentProcessor:
    pass

class EmailNotificationService:
    pass

# ❌ NÃO FAÇA - Verbos, abreviações
class ProcessUser:  # Verbo
    pass

class UsrRepo:  # Abreviação
    pass

class Manager:  # Muito genérico
    pass
```

### Constantes

```python
# ✅ FAÇA - UPPER_CASE com underscore
MAX_LOGIN_ATTEMPTS = 3
DEFAULT_TIMEOUT_SECONDS = 30
API_BASE_URL = "https://api.example.com"
SUPPORTED_FILE_EXTENSIONS = [".pdf", ".docx", ".txt"]

# ❌ NÃO FAÇA
maxLoginAttempts = 3
default_timeout = 30
```

### Booleans

```python
# ✅ FAÇA - Prefixos is_, has_, can_, should_
is_active = True
has_permission = check_permission(user)
can_edit = user.role == "admin"
should_retry = attempt_count < MAX_RETRIES

# ❌ NÃO FAÇA
active = True
permission = check_permission(user)
edit = user.role == "admin"
```

---

## 📁 Estrutura de Pastas

### Estrutura Recomendada

```
project/
├── src/
│   ├── domain/              # Regras de negócio puras
│   │   ├── entities/
│   │   │   ├── user.py
│   │   │   └── order.py
│   │   └── value_objects/
│   │       └── email.py
│   │
│   ├── application/         # Casos de uso
│   │   ├── use_cases/
│   │   │   ├── create_user.py
│   │   │   └── process_order.py
│   │   └── interfaces/
│   │       └── repositories.py
│   │
│   ├── infrastructure/      # Implementações concretas
│   │   ├── database/
│   │   │   ├── postgres.py
│   │   │   └── redis.py
│   │   ├── external_apis/
│   │   │   └── payment_gateway.py
│   │   └── messaging/
│   │       └── email_service.py
│   │
│   └── presentation/        # Interfaces
│       ├── api/
│       │   └── routes.py
│       └── cli/
│           └── commands.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── config/
│   ├── development.py
│   ├── production.py
│   └── test.py
│
├── docs/
│   ├── architecture.md
│   └── api.md
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Organização de Testes

```
tests/
├── unit/                    # Testes isolados, rápidos
│   ├── domain/
│   │   └── test_user.py
│   └── application/
│       └── test_create_user.py
│
├── integration/             # Testes com dependências reais
│   └── test_user_repository.py
│
└── e2e/                     # Testes fim-a-fim
    └── test_user_creation_flow.py
```

---

## 💻 Padrões de Código

### Funções Pequenas e Focadas

```python
# ✅ FAÇA - Funções pequenas, uma responsabilidade
def validate_user_data(data):
    validate_required_fields(data)
    validate_email_format(data["email"])
    validate_age_range(data["age"])

def validate_required_fields(data):
    required = ["name", "email", "age"]
    missing = [f for f in required if f not in data]
    if missing:
        raise ValueError(f"Campos obrigatórios: {missing}")

def validate_email_format(email):
    if "@" not in email or "." not in email:
        raise ValueError("Email inválido")

def validate_age_range(age):
    if not 0 < age < 150:
        raise ValueError("Idade inválida")

# ❌ NÃO FAÇA - Função gigante fazendo tudo
def validate_user_data(data):
    if "name" not in data or "email" not in data or "age" not in data:
        raise ValueError("Campos obrigatórios faltando")
    
    email = data["email"]
    if "@" not in email or "." not in email:
        raise ValueError("Email inválido")
    
    age = data["age"]
    if not isinstance(age, int) or age < 0 or age > 150:
        raise ValueError("Idade inválida")
    
    # ... mais 50 linhas de validações
```

### Early Return

```python
# ✅ FAÇA - Early return reduz aninhamento
def process_payment(order):
    if not order:
        return {"error": "Pedido inválido"}
    
    if order.total <= 0:
        return {"error": "Valor inválido"}
    
    if not order.customer.has_valid_payment:
        return {"error": "Método de pagamento inválido"}
    
    # Lógica principal sem aninhamento
    charge_payment(order)
    return {"success": True}

# ❌ NÃO FAÇA - Aninhamento excessivo
def process_payment(order):
    if order:
        if order.total > 0:
            if order.customer.has_valid_payment:
                charge_payment(order)
                return {"success": True}
            else:
                return {"error": "Método de pagamento inválido"}
        else:
            return {"error": "Valor inválido"}
    else:
        return {"error": "Pedido inválido"}
```

### Type Hints

```python
# ✅ FAÇA - Type hints para clareza
from typing import List, Optional, Dict

def find_users_by_age(
    min_age: int,
    max_age: int,
    limit: Optional[int] = None
) -> List[Dict[str, any]]:
    """
    Busca usuários por faixa etária.
    
    Args:
        min_age: Idade mínima (inclusive)
        max_age: Idade máxima (inclusive)
        limit: Número máximo de resultados
        
    Returns:
        Lista de dicionários com dados dos usuários
    """
    pass

# ❌ NÃO FAÇA - Sem type hints
def find_users_by_age(min_age, max_age, limit=None):
    pass
```

### Constantes Nomeadas

```python
# ✅ FAÇA - Usar constantes nomeadas
MAX_FILE_SIZE_MB = 10
ALLOWED_EXTENSIONS = [".pdf", ".docx", ".txt"]
DEFAULT_PAGE_SIZE = 20

def upload_file(file):
    if file.size > MAX_FILE_SIZE_MB * 1024 * 1024:
        raise ValueError(f"Arquivo maior que {MAX_FILE_SIZE_MB}MB")
    
    if not any(file.name.endswith(ext) for ext in ALLOWED_EXTENSIONS):
        raise ValueError("Extensão não permitida")

# ❌ NÃO FAÇA - Magic numbers
def upload_file(file):
    if file.size > 10485760:  # O que é esse número?
        raise ValueError("Arquivo muito grande")
    
    if not file.name.endswith((".pdf", ".docx", ".txt")):
        raise ValueError("Extensão não permitida")
```

---

## ⚠️ Tratamento de Erros

### Exceções Customizadas

```python
# ✅ FAÇA - Hierarquia de exceções clara
class ApplicationError(Exception):
    """Erro base da aplicação"""
    pass

class ValidationError(ApplicationError):
    """Erro de validação de dados"""
    pass

class NotFoundError(ApplicationError):
    """Recurso não encontrado"""
    pass

class UnauthorizedError(ApplicationError):
    """Acesso não autorizado"""
    pass

# Uso
def get_user(user_id):
    user = db.find(user_id)
    if not user:
        raise NotFoundError(f"Usuário {user_id} não encontrado")
    return user
```

### Try-Except Específico

```python
# ✅ FAÇA - Capturar exceções específicas
try:
    result = process_data(data)
except ValidationError as e:
    logger.warning(f"Validação falhou: {e}")
    return {"error": "dados_invalidos", "details": str(e)}
except DatabaseError as e:
    logger.error(f"Erro de banco: {e}")
    return {"error": "erro_sistema"}
except Exception as e:
    logger.critical(f"Erro inesperado: {e}")
    raise

# ❌ NÃO FAÇA - Capturar tudo genericamente
try:
    result = process_data(data)
except Exception:  # Muito genérico
    return {"error": "algo deu errado"}
```

### Fail Fast

```python
# ✅ FAÇA - Falhar cedo e claramente
def divide_numbers(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Divisão por zero não permitida")
    return a / b

def process_user(user_data: dict):
    if not user_data:
        raise ValueError("user_data não pode ser None/vazio")
    
    required_fields = ["name", "email"]
    for field in required_fields:
        if field not in user_data:
            raise ValidationError(f"Campo obrigatório ausente: {field}")
    
    # Prosseguir com confiança
    return create_user(user_data)

# ❌ NÃO FAÇA - Continuar com dados inválidos
def divide_numbers(a, b):
    if b != 0:
        return a / b
    return None  # Retornar None esconde o problema

def process_user(user_data):
    if user_data and "name" in user_data:
        # E se "email" não existir? Vai quebrar depois
        return create_user(user_data)
```

---

## 📋 Logging

### Níveis Apropriados

```python
import logging

logger = logging.getLogger(__name__)

# ✅ FAÇA - Usar níveis apropriados
def process_order(order_id):
    logger.debug(f"Iniciando processamento do pedido {order_id}")
    
    try:
        order = get_order(order_id)
        logger.info(f"Pedido {order_id} obtido com sucesso")
        
        charge_payment(order)
        logger.info(f"Pagamento processado para pedido {order_id}")
        
        send_confirmation(order)
        logger.info(f"Confirmação enviada para pedido {order_id}")
        
    except PaymentError as e:
        logger.error(f"Falha no pagamento do pedido {order_id}: {e}")
        raise
    except Exception as e:
        logger.critical(f"Erro crítico no pedido {order_id}: {e}")
        raise

# Níveis:
# DEBUG: Informações detalhadas para debugging
# INFO: Eventos importantes do fluxo normal
# WARNING: Algo inesperado mas recuperável
# ERROR: Erro que precisa atenção
# CRITICAL: Erro grave que pode parar o sistema
```

### Contexto Estruturado

```python
# ✅ FAÇA - Logging estruturado com contexto
logger.info(
    "Pedido processado",
    extra={
        "order_id": order.id,
        "customer_id": order.customer_id,
        "total": order.total,
        "items_count": len(order.items),
        "processing_time_ms": processing_time
    }
)

# ❌ NÃO FAÇA - Log sem contexto
logger.info("Pedido processado")
```

---

## 📝 Documentação

### Docstrings

```python
# ✅ FAÇA - Docstring completo
def calculate_shipping_cost(
    weight_kg: float,
    distance_km: float,
    is_express: bool = False
) -> float:
    """
    Calcula o custo de envio baseado em peso e distância.
    
    Args:
        weight_kg: Peso do pacote em quilogramas
        distance_km: Distância do envio em quilômetros
        is_express: Se True, aplica taxa de envio expresso
        
    Returns:
        Custo total do envio em reais (BRL)
        
    Raises:
        ValueError: Se weight_kg ou distance_km forem negativos
        
    Example:
        >>> calculate_shipping_cost(5.0, 100.0)
        25.50
        >>> calculate_shipping_cost(5.0, 100.0, is_express=True)
        38.25
    """
    if weight_kg < 0 or distance_km < 0:
        raise ValueError("Peso e distância devem ser positivos")
    
    base_cost = weight_kg * 2.5 + distance_km * 0.15
    
    if is_express:
        base_cost *= 1.5
    
    return round(base_cost, 2)
```

### README.md Completo

```markdown
# Nome do Projeto

Descrição clara e objetiva do que o projeto faz.

## Requisitos

- Python 3.10+
- PostgreSQL 14+
- Redis 6+

## Instalação

```bash
# Clone o repositório
git clone https://github.com/user/project.git

# Instale dependências
pip install -r requirements.txt

# Configure variáveis de ambiente
cp .env.example .env

# Execute migrations
python manage.py migrate
```

## Uso

```python
from project import Client

client = Client(api_key="your-key")
result = client.process_data(data)
```

## Arquitetura

Breve explicação da arquitetura.

## Contribuindo

Como contribuir para o projeto.

## Licença

MIT
```

---

## 🧪 Testes

### Estrutura de Testes

```python
# ✅ FAÇA - Testes claros e independentes
import pytest

class TestUserValidation:
    """Testes de validação de usuário"""
    
    def test_valid_user_passes_validation(self):
        """GIVEN: Dados válidos de usuário
           WHEN: Validação é executada
           THEN: Nenhuma exceção é levantada"""
        user_data = {
            "name": "João Silva",
            "email": "joao@example.com",
            "age": 30
        }
        
        # Não deve lançar exceção
        validate_user(user_data)
    
    def test_missing_email_raises_error(self):
        """GIVEN: Dados sem email
           WHEN: Validação é executada
           THEN: ValidationError é levantado"""
        user_data = {
            "name": "João Silva",
            "age": 30
        }
        
        with pytest.raises(ValidationError, match="email"):
            validate_user(user_data)
    
    def test_invalid_email_format_raises_error(self):
        """GIVEN: Email com formato inválido
           WHEN: Validação é executada
           THEN: ValidationError é levantado"""
        user_data = {
            "name": "João Silva",
            "email": "email_invalido",
            "age": 30
        }
        
        with pytest.raises(ValidationError, match="formato"):
            validate_user(user_data)
```

### Fixtures e Mocks

```python
# ✅ FAÇA - Usar fixtures para setup
@pytest.fixture
def sample_user():
    """Usuário de exemplo para testes"""
    return User(
        id=1,
        name="João Silva",
        email="joao@example.com"
    )

@pytest.fixture
def mock_database(monkeypatch):
    """Mock do banco de dados"""
    mock_db = MockDatabase()
    monkeypatch.setattr("myapp.database", mock_db)
    return mock_db

def test_user_creation(sample_user, mock_database):
    """Teste usando fixtures"""
    result = create_user(sample_user)
    assert result.id == 1
    assert mock_database.save.called
```

---

## ⚡ Performance

### Cache Inteligente

```python
# ✅ FAÇA - Cache para operações custosas
from functools import lru_cache

@lru_cache(maxsize=128)
def get_user_permissions(user_id: int) -> List[str]:
    """Cache de permissões por 128 usuários"""
    return db.query_permissions(user_id)

# Com expiração
import time
from functools import wraps

def timed_cache(seconds: int):
    def decorator(func):
        cache = {}
        
        @wraps(func)
        def wrapper(*args):
            now = time.time()
            key = args
            
            if key in cache:
                result, timestamp = cache[key]
                if now - timestamp < seconds:
                    return result
            
            result = func(*args)
            cache[key] = (result, now)
            return result
        
        return wrapper
    return decorator

@timed_cache(seconds=300)  # 5 minutos
def get_expensive_data(id: int):
    return fetch_from_api(id)
```

### Lazy Loading

```python
# ✅ FAÇA - Carregar dados sob demanda
class Report:
    def __init__(self, report_id):
        self.id = report_id
        self._data = None
    
    @property
    def data(self):
        """Carrega dados apenas quando necessário"""
        if self._data is None:
            self._data = self._load_data()
        return self._data
    
    def _load_data(self):
        return expensive_database_query(self.id)

# ❌ NÃO FAÇA - Carregar tudo antecipadamente
class Report:
    def __init__(self, report_id):
        self.id = report_id
        self.data = expensive_database_query(report_id)  # Sempre carrega
```

### Batch Processing

```python
# ✅ FAÇA - Processar em lotes
def process_users_in_batches(user_ids, batch_size=100):
    for i in range(0, len(user_ids), batch_size):
        batch = user_ids[i:i + batch_size]
        users = db.get_users(batch)  # Uma query
        process_batch(users)

# ❌ NÃO FAÇA - Um por vez
def process_users_individually(user_ids):
    for user_id in user_ids:
        user = db.get_user(user_id)  # N queries
        process_user(user)
```

---

## 🔒 Segurança

### Nunca Comite Segredos

```python
# ✅ FAÇA - Usar variáveis de ambiente
import os

API_KEY = os.getenv("API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

# ❌ NÃO FAÇA - Hard-coded
API_KEY = "sk-1234567890abcdef"  # NUNCA!
```

### Validação de Input

```python
# ✅ FAÇA - Sempre validar e sanitizar
def create_user(email: str):
    # Validar formato
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        raise ValueError("Email inválido")
    
    # Sanitizar
    email = email.lower().strip()
    
    # Prosseguir
    return save_user(email)

# ❌ NÃO FAÇA - Confiar no input
def create_user(email):
    return save_user(email)  # Perigoso!
```

### SQL Injection Prevention

```python
# ✅ FAÇA - Usar parametrização
def get_user(user_id):
    query = "SELECT * FROM users WHERE id = %s"
    return db.execute(query, (user_id,))

# ❌ NÃO FAÇA - String interpolation
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)  # SQL Injection!
```

---

## 📌 Checklist de Qualidade

Antes de fazer commit, verifique:

- [ ] Código segue SOLID
- [ ] Funções têm no máximo 20 linhas
- [ ] Variáveis têm nomes descritivos
- [ ] Type hints estão presentes
- [ ] Docstrings estão completos
- [ ] Testes unitários passam
- [ ] Sem segredos no código
- [ ] Logs apropriados adicionados
- [ ] Tratamento de erros adequado
- [ ] Código revisado (não commitei primeiro draft)

---

## 🎓 Recursos Adicionais

- [Clean Code - Robert C. Martin](https://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882)
- [Clean Architecture - Robert C. Martin](https://www.amazon.com/Clean-Architecture-Craftsmans-Software-Structure/dp/0134494164)
- [PEP 8 - Style Guide for Python](https://pep8.org/)
- [The Twelve-Factor App](https://12factor.net/)

---

**Lembre-se**: Código é lido 10x mais do que escrito. Escreva para humanos, não para máquinas