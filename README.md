# FinanceAI - Gestão Financeira Inteligente

Sistema SaaS completo de controle financeiro com inteligência artificial para pequenos negócios.

## 🚀 Quick Start

### Pré-requisitos
- Python 3.12+
- Node.js 20+
- npm ou Docker

### Instalação (Desenvolvimento Local)

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data  # Cria dados de exemplo
python manage.py runserver

# Frontend (outro terminal)
cd frontend
npm install
npm run dev
```

### Docker (Recomendado)

```bash
docker-compose up --build
```

**Ou use o script de inicialização:**
```bash
bash start.sh
```

## 📱 Acesso

| Serviço | URL | Credenciais |
|---------|-----|-------------|
| Frontend | http://localhost:5173 | demo / demo123456 |
| Backend API | http://localhost:8000 | - |
| Admin | http://localhost:8000/admin | demo / demo123456 |

## 🛠️ Stack Tecnológica

### Backend
- **Python 3.12** - Linguagem
- **Django 5.0** - Framework web
- **Django REST Framework** - API REST
- **JWT (SimpleJWT)** - Autenticação
- **SQLite** (dev) / **PostgreSQL** (prod) - Banco de dados
- **NumPy/Pandas** - Processamento numérico

### Frontend
- **React 18** - Framework UI
- **Vite** - Build tool
- **TypeScript** - Tipagem estática
- **TailwindCSS** - Estilização
- **Recharts** - Gráficos
- **React Router** - Navegação

### Infraestrutura
- **Docker** - Containerização
- **Nginx** - Servidor web (produção)

## 📋 Funcionalidades

### Core
- [x] Autenticação JWT (registro/login)
- [x] CRUD completo de transações
- [x] Categorização flexível
- [x] Dashboard com gráficos
- [x] Relatórios mensais
- [x] Filtros por data/categoria/tipo

### Módulo de IA
- [x] **Previsão de Fluxo de Caixa** - Média Móvel Ponderada (WMA)
- [x] **Detecção de Anomalias** - Z-Score com desvio padrão
- [x] **Insights Autom��ticos** - Tendências e alertas

## 📂 Estrutura do Projeto

```
financeai/
├── backend/
│   ├── financeai/           # Configurações Django
│   │   ├── settings.py       # Settings principais
│   │   ├── urls.py          # Rotas principais
│   │   └── wsgi.py          # WSGI app
│   └── apps/
│       ├── users/           # Autenticação e usuários
│       │   ├── models.py    # Modelo User customizado
│       │   ├── serializers.py
│       │   ├── views.py     # Endpoints auth
│       │   └── urls.py
│       ├── transactions/    # Transações financeiras
│       ├── categories/      # Categorias
│       ├── analytics/       # Dashboard e relatórios
│       └── ai_module/      # Módulo de IA
│           └── services/
│               ├── forecast.py   # Previsão WMA
│               ├── anomaly.py    # Detecção Z-Score
│               └── insights.py   # Insights automáticos
├── frontend/
│   ├── src/
│   │   ├── components/       # Componentes reutilizáveis
│   │   ├── pages/           # Páginas principais
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Transactions.tsx
│   │   │   ├── Reports.tsx
│   │   │   ├── Login.tsx
│   │   │   ├── Register.tsx
│   │   │   └── AIInsights.tsx
│   │   ├── services/         # Clientes API
│   │   ├── hooks/            # Custom hooks
│   │   └── contexts/        # React contexts
│   ├── package.json
│   ├── vite.config.ts
│   └── tailwind.config.js
├── docker/
│   ├── backend.Dockerfile
│   ├── frontend.Dockerfile
│   └── nginx.conf
├── docker-compose.yml
├── start.sh                  # Script de inicialização
└── README.md
```

## 🔌 API Endpoints

### Autenticação
| Método | Endpoint | Descrição |
|--------|----------|----------|
| POST | `/api/v1/auth/register/` | Cadastro de usuário |
| POST | `/api/v1/auth/login/` | Login (retorna JWT) |
| POST | `/api/v1/auth/logout/` | Logout |
| GET | `/api/v1/auth/me/` | Perfil do usuário |

### Transações
| Método | Endpoint | Descrição |
|--------|----------|----------|
| GET | `/api/v1/transactions/` | Listar transações |
| POST | `/api/v1/transactions/` | Criar transação |
| GET | `/api/v1/transactions/{id}/` | Detalhe |
| PUT | `/api/v1/transactions/{id}/` | Atualizar |
| DELETE | `/api/v1/transactions/{id}/` | Deletar |
| GET | `/api/v1/transactions/summary/` | Resumo mensal |
| GET | `/api/v1/transactions/balance/` | Saldo atual |

### Categorias
| Método | Endpoint | Descrição |
|--------|----------|----------|
| GET | `/api/v1/categories/` | Listar |
| POST | `/api/v1/categories/` | Criar |
| PUT | `/api/v1/categories/{id}/` | Editar |
| DELETE | `/api/v1/categories/{id}/` | Deletar |

### Analytics
| Método | Endpoint | Descrição |
|--------|----------|----------|
| GET | `/api/v1/analytics/dashboard/` | Dados do dashboard |
| GET | `/api/v1/analytics/monthly/` | Dados mensais |

### Módulo de IA
| Método | Endpoint | Descrição |
|--------|----------|----------|
| GET | `/api/v1/ai/forecast/` | Previsão 30 dias |
| GET | `/api/v1/ai/anomalies/` | Anomalias detectadas |
| GET | `/api/v1/ai/insights/` | Insights gerados |
| GET | `/api/v1/ai/runway/` | Dias de reserva |

## 🤖 Módulo de IA - Explicação Técnica

### 1. Previsão de Fluxo de Caixa
**Algoritmo**: Média Móvel Ponderada (WMA)

```python
WMA = Σ(Valor × Peso) / Σ(Pesos)
```

- Pesos crescem linearmente (1 a 3x) para dar mais peso a dados recentes
- Requer mínimo 7 dias de dados históricos
- Retorna previsão para 30 dias com confiança

### 2. Detecção de Anomalias
**Algoritmo**: Z-Score

```python
Z-Score = (Valor - Média) / Desvio_Padrão
Se |Z-Score| > 2 → Anomalia
```

- Identifica gastos fora do padrão por categoria
- Marca severidade: medium (|Z| > 2) ou high (|Z| > 3)
- Requer mínimo 5 transações por categoria

### 3. Insights Automáticos
Gera alertas baseados em regras:

- **Variação de gastos**: Alerta se mudança > 10% vs mês anterior
- **Saldo crítico**: Alerta se saldo < 30 dias de reserva
- **Categoria elevada**: Alerta se categoria > 40% dos gastos
- **Receitas pendentes**: Mostra valor a receber

## 🧪 Testes

```bash
# Backend
cd backend
python manage.py test

# Frontend
cd frontend
npm run lint
npm run build
```

## 📦 Deployment

### Render (Recomendado para iniciantes)
1. Conectar repositório GitHub
2. Criar serviços: Web (Django) + Postgres
3. Configurar variáveis de ambiente
4. Deploy automático

### Railway
1. Criar projeto
2. Adicionar Postgres
3. Deploy backend e frontend
4. Configurar domains

### Docker Completo
```bash
# Produção
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up --build

# Escalar
docker-compose up --scale backend=3
```

## 🔮 Roadmap

- [ ] Multitenancy (múltiplas empresas)
- [ ] Equipes e permissões
- [ ] Open Finance (integração bancária)
- [ ] App mobile (React Native)
- [ ] ML avançado (LSTM para séries temporais)
- [ ] Orçamentos e metas
- [ ] Notificações push
- [ ] Exportação PDF

## 📝 Licença

MIT License - Use livremente para projetos pessoais e comerciais.

## 👨‍💻 Autor

Desenvolvido como projeto de extensão universitária / portfólio profissional.

## 🙏 Créditos

- [Django](https://www.djangoproject.com/)
- [React](https://react.dev/)
- [TailwindCSS](https://tailwindcss.com/)
- [Recharts](https://recharts.org/)
- [Vite](https://vitejs.dev/)