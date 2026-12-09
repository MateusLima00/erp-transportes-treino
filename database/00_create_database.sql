-- Cria o banco de treinamento. Rodar conectado no master.
IF DB_ID('ERP_TREINO') IS NULL
BEGIN
    CREATE DATABASE ERP_TREINO COLLATE Latin1_General_CI_AS;
END
GO
ALTER DATABASE ERP_TREINO SET RECOVERY SIMPLE;  -- log pequeno durante cargas grandes
GO
