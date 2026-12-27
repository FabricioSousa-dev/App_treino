import sqlite3
from pathlib import Path

CAMINHO_BANCO = Path(__file__).resolve().parent.parent / 'treino.db'


def get_connection():
    '''
    Função para criar uma conexão com o banco de dados SQLite.
    Retorna um objeto de conexão.
    '''
    conn = sqlite3.connect(CAMINHO_BANCO)
    conn.execute('PRAGMA foreign_keys = ON')
    conn.row_factory = sqlite3.Row
    return conn

