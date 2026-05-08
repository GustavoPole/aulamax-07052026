from database import get_connection
from models.cinema import Cinema


class CinemaRepository:
    def save(self, cinema):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO cinemas (nome, cidade, estado, endereco, capacidade) VALUES (?, ?, ?, ?, ?)',
            (cinema.nome, cinema.cidade, cinema.estado, cinema.endereco, cinema.capacidade)
        )
        conn.commit()
        cinema.id = cursor.lastrowid
        conn.close()
        return cinema

    def find_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM cinemas')
        rows = cursor.fetchall()
        conn.close()
        return [self._to_model(r) for r in rows]

    def find_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM cinemas WHERE id = ?', (id,))
        row = cursor.fetchone()
        conn.close()
        return self._to_model(row) if row else None

    def _to_model(self, row):
        return Cinema(row['id'], row['nome'], row['cidade'], row['estado'], row['endereco'], row['capacidade'])
