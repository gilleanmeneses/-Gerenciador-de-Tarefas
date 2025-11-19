import sqlite3
from datetime import datetime

DB_NAME = "tarefas.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def criar_banco():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            prioridade TEXT,
            concluida INTEGER DEFAULT 0,
            data_criacao TEXT
        );
    """)

    conn.commit()
    conn.close()

def inserir_tarefa(titulo, descricao, prioridade):
    data_criacao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tarefas (titulo, descricao, prioridade, data_criacao)
        VALUES (?, ?, ?, ?);
    """, (titulo, descricao, prioridade, data_criacao))

    conn.commit()
    conn.close()


def listar_todas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tarefas")
    dados = cursor.fetchall()
    conn.close()
    return dados


def listar_por_prioridade(prio):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tarefas WHERE prioridade = ?", (prio,))
    dados = cursor.fetchall()
    conn.close()
    return dados


def listar_por_status(status):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tarefas WHERE concluida = ?", (status,))
    dados = cursor.fetchall()
    conn.close()
    return dados


def concluir_tarefa(id_tarefa):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id_tarefa,))
    conn.commit()
    conn.close()


def excluir_tarefa(id_tarefa):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    conn.commit()
    conn.close()