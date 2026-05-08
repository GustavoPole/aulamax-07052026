from database import get_connection
from models.filme import Filme


class FilmeRepository:
    def save(self, filme):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO filmes (titulo, duracao_minutos, genero, diretor, elenco) VALUES (?, ?, ?, ?, ?)',
            (filme.titulo, filme.duracao_minutos, filme.genero, filme.diretor, filme.elenco)
        )
        conn.commit()
        filme.id = cursor.lastrowid
        conn.close()
        return filme

    def find_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM filmes')
        rows = cursor.fetchall()
        conn.close()
        return [self._to_model(r) for r in rows]

    def find_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM filmes WHERE id = ?', (id,))
        row = cursor.fetchone()
        conn.close()
        return self._to_model(row) if row else None

    def _to_model(self, row):
        return Filme(row['id'], row['titulo'], row['duracao_minutos'], row['genero'], row['diretor'], row['elenco'])
