## 🏆 IMDb Oscar Winners Scraper
Este projeto consiste em um script Python que realiza o Web Scraping da lista de filmes vencedores do Oscar (Melhor Filme) diretamente do IMDb. O objetivo é extrair dados estruturados, tratá-los e armazená-los em um banco de dados local para futuras análises.

🚀 Funcionalidades
Extração Automática: Coleta títulos, anos e durações diretamente do HTML e de metadados JSON-LD do IMDb.

Data Cleaning: Tratamento de strings para converter formatos de tempo (ISO 8601) em formatos legíveis e limpeza de caracteres especiais.

Persistência de Dados: Armazenamento automático em banco de dados SQLite, gerando um arquivo .db pronto para consultas SQL ou integração com Power BI.

🛠️ Tecnologias Utilizadas
Python 3.13

Requests: Para requisições HTTP.

BeautifulSoup4: Para navegação e extração de dados do HTML.

Pandas: Para estruturação de dados e carga no banco.

SQLite3: Para armazenamento dos dados em SQL.

Regex: Para limpeza e padronização de dados textuais.

📋 Pré-requisitos
Antes de começar, você precisará ter o Python instalado em sua máquina. Recomenda-se o uso de um ambiente virtual.

1. Configurar o Ambiente Virtual (venv)
No terminal, dentro da pasta do projeto, execute:

Bash
python -m venv venv
2. Ativar o venv
Windows: .\venv\Scripts\Activate.ps1

Linux/Mac: source venv/Scripts/activate

3. Instalar dependências
Bash
pip install -r requirements.txt
📦 Como rodar o projeto
Basta executar o script principal:

Bash
python scraper_imdb.py
Ao final da execução, um arquivo chamado oscar_winners.db será criado na raiz do projeto contendo a tabela vencedores.

📊 Estrutura do Banco de Dados
A tabela vencedores possui as seguintes colunas: | Coluna | Descrição | | :--- | :--- | | titulo | Nome do filme vencedor | | ano | Ano de lançamento | | duracao | Tempo de duração formatado | | fonte | Origem do dado (IMDb) |


---

## 👋 Contato

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/adriano-soares-queiroz/)

---


> Projeto desenvolvido por **Adriano Soares**, unindo experiência em logística e análise de dados.