# Desafio QA Automation - Accenture

Projeto de automação de testes desenvolvido como parte do desafio técnico da Accenture, abrangendo testes de API e interface web para o site [DemoQA](https://demoqa.com/).

## Sobre o Projeto

Este projeto demonstra habilidades em automação de testes, cobrindo dois cenários principais:

### Parte 1 - Testes de API
Automação completa do fluxo de gerenciamento de usuários e locação de livros através da API do DemoQA:
- Criação de usuário
- Geração de token de autenticação
- Autorização de usuário
- Listagem de livros disponíveis
- Locação de livros
- Consulta de detalhes do usuário

### Parte 2 - Testes de Interface
Cinco cenários de automação web utilizando Selenium WebDriver:
1. **Formulário**: Preenchimento completo com dados aleatórios e validação
2. **Nova Janela**: Manipulação de múltiplas janelas do navegador
3. **Tabela Web**: CRUD completo de registros
4. **Barra de Progresso**: Controle e validação de progresso
5. **Sortable**: Manipulação de elementos com drag and drop

## Tecnologias Utilizadas

- **Python 3.x** - Linguagem principal
- **Pytest** - Framework de testes
- **Selenium WebDriver** - Automação web
- **Requests** - Requisições HTTP para API
- **Faker** - Geração de dados fictícios
- **Chrome WebDriver** - Driver do navegador

## Estrutura do Projeto

```
desafio-qa-automation/
│
├── pages/                          # Page Objects
│   ├── forms_page.py              # Interações com formulários
│   ├── progress_page.py           # Interações com barra de progresso
│   ├── sortable_page.py           # Interações com elementos sortable
│   ├── table_page.py              # Interações com web tables
│   └── window_page.py             # Interações com janelas
│
├── services/                       # Camada de serviços API
│   └── api_services.py            # Abstração das chamadas de API
│
├── tests/                          # Testes automatizados
│   ├── api/
│   │   └── test_api.py            # Testes de API
│   └── ui/
│       ├── conftest.py            # Configurações do Pytest (fixtures)
│       ├── test_forms.py          # Testes de formulário
│       ├── test_progress_bar.py   # Testes de barra de progresso
│       ├── test_sortable.py       # Testes de sortable
│       ├── test_table.py          # Testes de tabela
│       └── test_window.py         # Testes de janelas
│
├── utils/                          # Utilitários
│   └── fake_info_generator.py     # Gerador de dados fictícios
│
├── resources/                      # Recursos estáticos
│   └── arquivo.txt                # Arquivo para upload nos testes
│
├── .gitignore                      # Arquivos ignorados pelo Git
├── pytest.ini                      # Configurações do Pytest
└── README.md                       # Este arquivo
```

## Pré-requisitos

- Python 3.8+
- Google Chrome (versão atualizada)
- ChromeDriver compatível com sua versão do Chrome
- Git

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/desafio-qa-automation.git
cd desafio-qa-automation
```

### 2. Crie um ambiente virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Se o arquivo `requirements.txt` não existir, instale manualmente:

```bash
pip install pytest selenium requests faker
```

## Execução dos Testes

### Executar todos os testes

```bash
pytest
```

### Executar apenas testes de API

```bash
pytest tests/api/
```

### Executar apenas testes de UI

```bash
pytest tests/ui/
```

### Executar um teste específico

```bash
pytest tests/api/test_api.py::test_full_challenge
pytest tests/ui/test_forms.py::test_form
```

### Executar com mais verbosidade

```bash
pytest -v -s
```

## Testes Implementados

### Testes de API

**Arquivo:** `tests/api/test_api.py`

**Cenário:** `test_full_challenge`
- Criação de usuário com credenciais únicas
- Geração de token JWT
- Validação de autorização
- Listagem de livros disponíveis
- Locação de 2 livros
- Consulta de detalhes do usuário com livros alugados

### Testes de Interface

**1. Formulário** (`test_forms.py`)
- Acessa a página de formulários
- Preenche todos os campos com dados gerados pelo Faker
- Faz upload de arquivo
- Seleciona opções aleatórias (gênero, hobbies, state, city)
- Valida popup de confirmação

**2. Nova Janela** (`test_window.py`)
- Acessa a página de Browser Windows
- Abre nova janela
- Troca o foco para a nova janela
- Valida texto específico
- Fecha a janela e retorna ao contexto principal

**3. Tabela Web** (`test_table.py`)
- Cria novo registro com dados fictícios
- Busca o registro criado
- Edita o registro
- Valida as alterações
- Deleta o registro
- Confirma exclusão

**4. Barra de Progresso** (`test_progress_bar.py`)
- Inicia a barra de progresso
- Para antes de 25%
- Valida o valor pausado
- Retoma até 100%
- Reseta a barra
- Valida o reset

**5. Sortable** (`test_sortable.py`)
- Acessa lista de elementos
- Verifica ordem inicial
- Se necessário, desordena primeiro
- Ordena elementos em ordem crescente usando drag and drop
- Valida a ordenação final

## Observações

- Os testes de UI utilizam o Chrome como navegador padrão
- Certifique-se de ter uma conexão estável com a internet
- Dados gerados são únicos a cada execução (via Faker)

---

**Desenvolvido como parte do Desafio QA Automation Engineer - Accenture**