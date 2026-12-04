# ELT Project Template

Template simples e customizável de pipeline ELT em Python.
Os dados são extraídos, carregados brutos no banco e transformados
com SQL dentro do próprio banco.

## Fluxo
Fonte -> (Extract) -> (Load) `raw` -> (Transform SQL) `staging` -> `marts`

## Estrutura
- `src/core/` – classes base abstratas (Extract, Load, Transform)
- `src/extracts/` – implementações de extração
- `src/loaders/` – carga dos dados brutos no schema `raw`
- `src/transform/` – executor dos arquivos SQL
- `sql/` – transformações em SQL, executadas em ordem alfabética (`01_`, `02_`...)
- `main.py` – orquestra o pipeline

## Como usar
1. Siga o passo a passo em `comandos_venv.txt`.
2. Copie `.env.example` para `.env` e preencha com seus dados.
3. Coloque seu arquivo em `data/entrada.csv` (ou crie um novo Extractor).
4. Ajuste os SQLs em `sql/` e rode `python main.py`.
