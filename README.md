# ETL & ELT Templates
 
Dois templates prontos em **Python + Polars** para começar pipelines de dados rapidamente: um modelo **ETL** (transforma com Polars antes de carregar) e um modelo **ELT** (carrega bruto e transforma com SQL dentro do banco).
 
A estrutura é modular, baseada em classes abstratas, então você troca a fonte, a transformação ou o destino sem reescrever o projeto inteiro.
 
---
 
## Estrutura do repositório
 
```
etl-elt-templates/
├── etl_project_template/   # Extract -> Transform (Polars) -> Load
├── elt_project_template/   # Extract -> Load (raw) -> Transform (SQL)
└── README.md
```
 
Cada pasta é um projeto independente, com seu próprio `main.py`, `requirements.txt` e `.env.example`.
 
---
 
## ETL ou ELT: qual escolher?
 
| | ETL | ELT |
|---|---|---|
| Fluxo | Extrai, transforma e carrega | Extrai, carrega bruto e transforma |
| Onde transforma | Em Python (Polars) | No banco, com SQL |
| Dado bruto no destino | Não | Sim (schema `raw`) |
| Bom para | Limpeza e regras escritas em código | Data warehouse, reprocessar sem reextrair |
| Camadas no banco | Tabela final | `raw` -> `staging` -> `marts` |
 
**Regra prática:** use ETL quando a lógica é mais simples de escrever em Polars; use ELT quando você quer guardar o dado original e deixar o banco fazer o trabalho pesado.
 
---
 
## Modelo ETL
 
```
etl_project_template/
├── src/
│   ├── core/        # BaseExtractor, BaseTransformer, BaseLoader
│   ├── extracts/    # extract.py   (exemplo: CsvExtractor)
│   ├── transform/   # transform.py (exemplo: DefaultTransformer)
│   └── loaders/     # load.py      (exemplo: PostgresLoader)
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── comandos_venv.txt
```
 
O `transform()` recebe um `pl.DataFrame` e devolve outro `pl.DataFrame`.
 
## Modelo ELT
 
```
elt_project_template/
├── src/
│   ├── core/        # BaseExtractor, BaseLoader, BaseTransformer
│   ├── extracts/    # extract.py   (exemplo: CsvExtractor)
│   ├── loaders/     # load.py      (exemplo: PostgresRawLoader)
│   └── transform/   # transform.py (SqlTransformer)
├── sql/             # 01_staging.sql, 02_marts.sql ...
├── data/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── comandos_venv.txt
```
 
O `transform()` executa, em ordem alfabética, os arquivos `.sql` da pasta `sql/`. Para criar uma nova etapa, basta adicionar um arquivo como `03_algo.sql`.
 
---
 
## Tecnologias
 
- Python 3.10+
- [Polars](https://pola.rs/) (leitura e transformação de dados)
- ADBC (`adbc-driver-postgresql`) para gravar DataFrames Polars no PostgreSQL
- SQLAlchemy + psycopg2 (criação de schemas e execução dos SQLs)
- python-dotenv
- pyarrow
 
---
 
## Como usar
 
1. **Clone o repositório e entre na pasta do modelo escolhido:**
```bash
git clone https://github.com/SEU_USUARIO/etl-elt-templates.git
cd etl-elt-templates/etl_project_template   # ou elt_project_template
```
 
2. **Crie e ative o ambiente virtual** (detalhes completos em `comandos_venv.txt`):
```bash
python -m venv .venv
source .venv/bin/activate        # Linux / WSL / macOS
.venv\Scripts\Activate.ps1       # Windows PowerShell
```
 
3. **Instale as dependências:**
```bash
pip install -r requirements.txt
```
 
4. **Configure as variáveis de ambiente:**
```bash
cp .env.example .env
```
   Preencha o `.env` com os dados do seu banco:
```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=seu_banco
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
```
   > O `.env` já está no `.gitignore`. Nunca suba senhas reais.
 
5. **Adapte o pipeline** (veja a seção abaixo) e execute:
```bash
python main.py
```
 
---
 
## Como customizar
 
Cada etapa é uma classe que herda de uma base em `src/core/`. Exemplo de uma nova fonte de dados:
 
```python
import polars as pl
from src.core.base_extractor import BaseExtractor
 
class ApiExtractor(BaseExtractor):
    def extract(self) -> pl.DataFrame:
        # busque os dados da sua API aqui
        return pl.DataFrame(...)
```
 
Depois, troque a classe usada no `run_pipeline()` do `main.py`. O mesmo vale para novos transformers e loaders.
 
---
 
## Logs
 
Os dois modelos escrevem logs no terminal e em arquivo (`etl.log` / `elt.log`). Se o pipeline falhar, o erro completo fica registrado. Arquivos `.log` são ignorados pelo Git.
 
---
 
## Boas práticas incluídas
 
- Separação clara entre extração, transformação e carga
- Configuração por variáveis de ambiente
- `.gitignore` pronto para ambientes virtuais, segredos, logs e dados locais
- Transações por arquivo SQL no modelo ELT
 
## Próximos passos sugeridos
 
- Agendar a execução (cron, Airflow, Prefect)
- Adicionar testes em uma pasta `tests/`
- Usar `LazyFrame` do Polars (`pl.scan_csv`) para arquivos grandes
- Usar dbt no modelo ELT quando o número de SQLs crescer
- Containerizar com Docker
 
---
 
## Licença
 
Distribuído sob a licença MIT. Use, modifique e adapte livremente.
 