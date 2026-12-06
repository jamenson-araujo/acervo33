# 🎵 Acervo33 - Sistema Web para Gestão de Acervos Musicais

Aplicação web orientada a objetos desenvolvida em **Python** com o framework **Django** e banco de dados relacional **MySQL** para catalogação e gerenciamento de coleções musicais.

## Funcionalidades
- **Gestão de Artistas:** Cadastro, edição, busca e exclusão de artistas.
- **Catalogação de Álbuns:** Vinculação de álbuns aos seus respectivos artistas.
- **Gestão de Faixas (Músicas):** Organização numerada das músicas dentro de cada álbum com marcação de favoritas (via `TabularInline`).
- **Controle de Mídias Físicas:** Registro de discos de Vinil, CDs e Fitas Cassete com estado de conservação vinculados ao álbum.
- **Interface Gráfica Integrada:** Painel administrativo completo para realização do CRUD.

## 📁 Estrutura do Projeto

```text
acervo33/
├── acervo33/                  # Configurações principais do projeto Django
│   ├── __init__.py            # Inicialização do driver PyMySQL
│   ├── asgi.py                # Configuração ASGI
│   ├── settings.py            # Configurações do banco de dados, apps e variáveis de ambiente
│   ├── urls.py                # Rotas principais da aplicação
│   └── wsgi.py                # Configuração WSGI
├── catalogo/                  # Aplicação principal (Domínio do negócio)
│   ├── migrations/            # Histórico de migrações do app
│   ├── __init__.py
│   ├── admin.py               # Configuração da interface administrativa (CRUD e Inlines)
│   ├── apps.py                # Configuração do app catálogo
│   ├── models.py              # Mapeamento ORM das entidades (Artista, Album, Musica, MidiaFisica)
│   ├── tests.py               # Estrutura padrão de testes do app
│   └── views.py               # Controladores de visualização
├── database/                  # Scripts SQL de estruturação do banco
│   └── schema.sql             # DDL para criação das tabelas no MySQL 8.0
├── docs/                      # Documentação e artefatos acadêmicos
│   └── evidencias/            # Capturas de tela dos testes e validação do sistema
├── .env.example               # Modelo de variáveis de ambiente para configuração local
├── .gitignore                 # Regras de exclusão de arquivos sensíveis e temporários no Git
├── manage.py                  # Utilitário de linha de comando do Django
├── README.md                  # Documentação principal e diagramas do projeto
└── requirements.txt           # Dependências Python do projeto (Django, PyMySQL, python-dotenv)
```

## Tecnologias Utilizadas
- **Linguagem:** Python 3.12+
- **Framework Web:** Django (Arquitetura MVT)
- **Banco de Dados:** MySQL 8.0
- **Bibliotecas:** PyMySQL, python-dotenv

## Banco de Dados
A base de dados `acervo33` é normalizada em **Terceira Forma Normal (3FN)** para garantir a eliminação de redundâncias e anomalias de atualização, separando o conceito lógico da obra (`albuns` e `musicas`) do suporte físico (`midias_fisicas`).

### Dicionário de Dados

**Tabela: `artistas`**
| Coluna | Tipo de Dado | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | Identificador único |
| `nome` | VARCHAR(100) | NOT NULL | Nome do artista ou banda |
| `nacionalidade` | VARCHAR(50) | NULL | País de origem do artista |

**Tabela: `albuns`**
| Coluna | Tipo de Dado | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | Identificador único |
| `titulo` | VARCHAR(150) | NOT NULL | Título da obra |
| `ano_lancamento` | INT | NULL | Ano de lançamento do álbum |
| `artista_id` | INT | FOREIGN KEY, NOT NULL | Vínculo com `artistas.id` (`ON DELETE RESTRICT`) |

**Tabela: `musicas`**
| Coluna | Tipo de Dado | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | Identificador único |
| `titulo` | VARCHAR(150) | NOT NULL | Nome da faixa |
| `faixa_numero` | INT | NOT NULL | Posição na tracklist |
| `favorita` | BOOLEAN | DEFAULT FALSE | Indicador de destaque |
| `album_id` | INT | FOREIGN KEY, NOT NULL | Vínculo com `albuns.id` (`ON DELETE CASCADE`) |

**Tabela: `midias_fisicas`**
| Coluna | Tipo de Dado | Restrições | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | INT | PRIMARY KEY, AUTO_INCREMENT | Identificador único |
| `tipo` | VARCHAR(30) | NOT NULL | Formato físico (Vinil, CD, Fita Cassete) |
| `estado_conservacao` | VARCHAR(50) | NULL | Condição de conservação do item |
| `album_id` | INT | FOREIGN KEY, NOT NULL | Vínculo com `albuns.id` (`ON DELETE CASCADE`) |

---

## Diagrama de Classes (ORM)

```mermaid
classDiagram
    class models_Model {
        <<Django ORM Base>>
    }

    class Artista {
        +int id
        +string nome
        +string nacionalidade
        +__str__() string
    }

    class Album {
        +int id
        +string titulo
        +int ano_lancamento
        +Artista artista
        +__str__() string
    }

    class Musica {
        +int id
        +string titulo
        +int faixa_numero
        +bool favorita
        +Album album
        +__str__() string
    }

    class MidiaFisica {
        +int id
        +string tipo
        +string estado_conservacao
        +Album album
        +__str__() string
    }

    models_Model <|-- Artista
    models_Model <|-- Album
    models_Model <|-- Musica
    models_Model <|-- MidiaFisica

    Artista "1" -- "0..*" Album : possui
    Album "1" *-- "0..*" Musica : contem
    Album "1" *-- "0..*" MidiaFisica : possui
```

## Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/jamenson-araujo/acervo33.git](https://github.com/seu-usuario/acervo33.git)
   cd acervo33
   ```

2. **Crie e ative o ambiente virtual (`venv`):**
   ```bash
   python -m venv venv

   # No Linux/macOS:
   source venv/bin/activate

   # No Windows:
   venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o banco de dados MySQL:**
   Execute o script `database/schema.sql` no seu servidor MySQL para criar o banco `acervo33` e as tabelas de domínio.

5. **Configure as variáveis de ambiente:**
   Copie o arquivo `.env.example` para `.env` e preencha suas credenciais locais do MySQL (`DB_NAME`, `DB_USER`, `DB_PASSWORD`).

6. **Aplique as migrações internas do Django e crie o usuário administrador:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

7. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```
   Acesse **`http://127.0.0.1:8000`** no navegador e faça login com o usuário criado.