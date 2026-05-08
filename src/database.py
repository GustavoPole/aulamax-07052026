import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'cinema.db')


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS cinemas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            endereco TEXT NOT NULL,
            capacidade INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS filmes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            duracao_minutos INTEGER NOT NULL,
            genero TEXT NOT NULL,
            diretor TEXT NOT NULL,
            elenco TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS sessoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cinema_id INTEGER NOT NULL,
            filme_id INTEGER NOT NULL,
            data_hora TEXT NOT NULL,
            sala TEXT NOT NULL,
            FOREIGN KEY (cinema_id) REFERENCES cinemas(id),
            FOREIGN KEY (filme_id) REFERENCES filmes(id)
        );

        CREATE TABLE IF NOT EXISTS registros_publico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sessao_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            publico INTEGER NOT NULL,
            FOREIGN KEY (sessao_id) REFERENCES sessoes(id)
        );
    ''')
    conn.commit()
    conn.close()
