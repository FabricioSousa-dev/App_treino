from pathlib import Path
import sqlite3

CAMIMHO_BANCO = Path(__file__).resolve().parent.parent / 'treino.db'

def get_connection():
    '''
    Função para criar uma conexão com o banco de dados SQLite.
    Retorna um objeto de conexão.
    '''
    conn = sqlite3.connect(CAMIMHO_BANCO)
    conn.execute('PRAGMA foreign_keys = ON')
    conn.row_factory = sqlite3.Row
    return conn

