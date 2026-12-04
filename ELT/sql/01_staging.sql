-- Camada STAGING: limpa e tipa os dados brutos (exemplo)
CREATE SCHEMA IF NOT EXISTS staging;

DROP TABLE IF EXISTS staging.minha_tabela;

CREATE TABLE staging.minha_tabela AS
SELECT DISTINCT
    TRIM(coluna_texto)        AS coluna_texto,
    CAST(coluna_numero AS INT) AS coluna_numero
FROM raw.minha_tabela
WHERE coluna_texto IS NOT NULL;
