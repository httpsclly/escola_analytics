Tabelas principais:

aluno – dados dos alunos
disciplina – matérias
nota – notas por aluno, disciplina e período
----------------------------------------------------
Sistema em Python + MySQL para controle e análise de desempenho escolar.

O projeto permite:
- Cadastrar alunos e disciplinas
- Lançar notas por ano letivo e período
- Calcular a média geral do aluno no ano
- Verificar se o aluno tem chance de passar (Aprovado, Recuperação, Reprovado)
- Servir como base para análises de dados educacionais

#Tecnologias

- Python 
- MySQL
- mysql-connector-python
- python-dotenv
- pandas e matplotlib para análises e gráficos

#Configuração do banco de dados

1. Crie o banco:

```sql
CREATE DATABASE IF NOT EXISTS school_data;
USE school_data;

CREATE TABLE aluno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    matricula VARCHAR(20) NOT NULL UNIQUE
);

CREATE TABLE disciplina (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE nota (
    id INT AUTO_INCREMENT PRIMARY KEY,
    aluno_id INT NOT NULL,
    disciplina_id INT NOT NULL,
    ano_letivo INT NOT NULL,
    periodo INT NOT NULL,
    nota DECIMAL(5,2) NOT NULL,
    CONSTRAINT fk_nota_aluno FOREIGN KEY (aluno_id) REFERENCES aluno(id),
    CONSTRAINT fk_nota_disc FOREIGN KEY (disciplina_id) REFERENCES disciplina(id)
);
