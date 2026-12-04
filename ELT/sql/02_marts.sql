-- Camada MARTS: tabelas finais prontas para análise (exemplo)
CREATE SCHEMA IF NOT EXISTS marts;

DROP TABLE IF EXISTS marts.resumo;

CREATE TABLE marts.resumo AS
SELECT
    coluna_texto,
    COUNT(*)           AS total,
    SUM(coluna_numero) AS soma
FROM staging.minha_tabela
GROUP BY coluna_texto;
