# 🏥 Sistema de Triagem de Pacientes

Sistema inteligente de gerenciamento de filas de atendimento hospitalar, organizando pacientes por prioridade usando **Árvore AVL** (Árvore Binária Balanceada).

## 🎯 Motivação

Em ambientes de saúde, o atendimento por ordem de chegada pode ser perigoso. Este sistema garante que:
- Pacientes em estado crítico sejam atendidos primeiro
- A fila seja organizada de forma eficiente e justa
- Não haja perda de tempo em situações de emergência

## 🚀 Tecnologias

- **Python 3.11+**
- **Django 4.2** - Framework web
- **Docker** - Containerização
- **Estrutura de Dados**: Árvore AVL (balanceamento automático)
- **Persistência**: JSON

## 📂 Estrutura do Projeto

```
triagem-pacientes/
├── dados/
│   └── pacientes.json          # Banco de dados em JSON
├── triagem/
│   ├── paciente.py            # Modelo de dados do paciente
│   ├── arvore_avl.py          # Implementação da Árvore AVL
│   ├── persistencia.py        # Leitura/escrita JSON
│   ├── views.py               # Lógica da aplicação
│   └── templates/             # Interface HTML
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🔧 Como Executar

### Opção 1: Com Docker (Recomendado)

```bash
# Clone o repositório
git clone <seu-repositorio>
cd triagem-pacientes

# Execute com Docker Compose
docker-compose up --build

# Acesse no navegador (USE LOCALHOST, NÃO 0.0.0.0)
http://localhost:8000
```

### Opção 2: Sem Docker

```bash
# Instale as dependências
pip install -r requirements.txt

# Execute as migrações
python manage.py migrate

# Inicie o servidor
python manage.py runserver

# Acesse no navegador
http://localhost:8000
```

## ✨ Funcionalidades

### 1️⃣ Cadastrar Paciente
- Nome, idade e prioridade (1 a 5)
- ID gerado automaticamente
- Inserção na Árvore AVL com balanceamento automático

### 2️⃣ Visualizar Fila
- Lista ordenada por prioridade
- Indicadores visuais de urgência
- Contador de pacientes aguardando

### 3️⃣ Atender Paciente
- Remove o paciente de maior prioridade
- Atualiza automaticamente a fila

### 4️⃣ Buscar Paciente
- Busca rápida por ID
- Exibe informações completas

### 5️⃣ Remover Paciente
- Remove paciente específico da fila
- Rebalanceia árvore automaticamente

## 🌲 Por que Árvore AVL?

A **Árvore AVL** garante:
- ✅ **Busca eficiente**: O(log n)
- ✅ **Inserção eficiente**: O(log n)
- ✅ **Remoção eficiente**: O(log n)
- ✅ **Balanceamento automático**: Mantém altura mínima
- ✅ **Organização por prioridade**: Atendimento justo

### Sistema de Prioridades

| Prioridade | Descrição | Exemplo |
|------------|-----------|---------|
| 🔴 **5** | Emergência (risco de morte) | Parada cardíaca, hemorragia grave |
| 🟠 **4** | Muito urgente | Fraturas expostas, dor intensa |
| 🟡 **3** | Urgente | Febre alta, vômitos persistentes |
| 🔵 **2** | Pouco urgente | Resfriados, dores leves |
| ⚪ **1** | Não urgente | Consultas de rotina |

## 📊 Exemplo de Uso

```python
# Inserir pacientes
Paciente(1, "João Silva", 45, 5)      # Emergência
Paciente(2, "Maria Santos", 30, 3)    # Urgente
Paciente(3, "Pedro Costa", 60, 4)     # Muito urgente

# Ordem de atendimento (após balanceamento AVL)
1. João Silva (Prioridade 5)
2. Pedro Costa (Prioridade 4)
3. Maria Santos (Prioridade 3)
```

## 🎨 Interface

A interface web oferece:
- 🎨 Design moderno e responsivo
- 🔔 Notificações de ações (sucesso/erro)
- 📱 Compatível com mobile
- 🎯 Indicadores visuais de prioridade

## 🔄 Próximos Passos

- [ ] Adicionar autenticação de usuários
- [ ] Histórico de atendimentos
- [ ] Relatórios e estatísticas
- [ ] Notificações em tempo real
- [ ] API REST para integração
- [ ] Migrar de JSON para PostgreSQL
- [ ] Testes unitários completos
- [ ] Deploy em produção

## 📚 Conceitos Aprendidos

- Estruturas de dados avançadas (Árvore AVL)
- Algoritmos de balanceamento
- Persistência de dados
- Framework Django
- Containerização com Docker
- Interface web responsiva

## 👨‍💻 Autor

Desenvolvido como projeto de estudo de estruturas de dados aplicadas a problemas reais.

## 📄 Licença

Este projeto é de código aberto para fins educacionais.

---

**Feito com ❤️ e Python**
