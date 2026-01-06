from db import get_connection

#--Aluno-- 
def cadastrar_aluno(nome, matricula):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO aluno (nome, matricula) VALUES (%s, %s)"
    cursor.execute(sql, (nome, matricula))
    conn.commit()
    cursor.close()
    conn.close()


#--Disciplina-- 

def cadastrar_disciplina(nome):
    conn = get_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO disciplina (nome) VALUES (%s)"
    cursor.execute(sql, (nome,))
    conn.commit()
    cursor.close()
    conn.close()


#--Nota-- 

def lancar_nota(matricula_aluno, nome_disciplina, ano_letivo, periodo, nota):
    conn = get_connection()
    cursor = conn.cursor(buffered=True)  # <- importante

    # 1) Buscar aluno_id
    cursor.execute("SELECT id FROM aluno WHERE matricula = %s", (matricula_aluno,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        raise ValueError(f"Aluno com matrícula {matricula_aluno} não encontrado.")
    aluno_id = row[0]

    cursor.execute("SELECT id FROM disciplina WHERE nome = %s", (nome_disciplina,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        raise ValueError(f"Disciplina '{nome_disciplina}' não encontrada.")
    disciplina_id = row[0]

    sql_insert = """
        INSERT INTO nota (aluno_id, disciplina_id, ano_letivo, periodo, nota)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql_insert, (aluno_id, disciplina_id, ano_letivo, periodo, nota))
    conn.commit()

    cursor.close()
    conn.close()


#--Calculo e Situação do aluno.-- 

def calcular_media_geral_aluno_ano(matricula_aluno, ano_letivo):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """
        SELECT AVG(n.nota)
        FROM nota n
        JOIN aluno a ON a.id = n.aluno_id
        WHERE a.matricula = %s
          AND n.ano_letivo = %s
    """
    cursor.execute(sql, (matricula_aluno, ano_letivo))
    row = cursor.fetchone()
    cursor.close()
    conn.close()

    if row is None or row[0] is None:
        return None
    return float(row[0])


def classificar_situacao(media, corte_aprov=7.0, corte_rec=5.0):
    if media is None:
        return "Sem notas registradas", "NÃO"

    if media >= corte_aprov:
        return "Aprovado", "SIM"
    elif media >= corte_rec:
        return "Recuperação (ainda tem chance de passar)", "SIM"
    else:
        return "Reprovado", "NÃO"
