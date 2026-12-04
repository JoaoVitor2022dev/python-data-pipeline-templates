# ETL Project Template

Template simples e customizável de pipeline ETL em Python.

## Estrutura
- `src/core/` – classes base abstratas (contratos de Extract, Transform, Load)
- `src/extracts/` – implementações de extração
- `src/transform/` – implementações de transformação
- `src/loaders/` – implementações de carga
- `main.py` – orquestra o pipeline

## Como usar
1. Siga o passo a passo em `comandos_venv.txt`.
2. Copie `.env.example` para `.env` e preencha com seus dados.
3. Crie novas fontes/destinos herdando de `BaseExtractor`, `BaseTransformer` ou `BaseLoader`.
4. Ajuste o `run_pipeline()` no `main.py` e rode `python main.py`.
