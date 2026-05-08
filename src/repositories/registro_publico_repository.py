from database import get_connection
from models.registro_publico import RegistroPublico


class RegistroPublicoRepository:
    def save(self, registro):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO registros_publico (sessao_id, data, publico) VALUES (?, ?, ?)',
            (registro.sessao_id, registro.data, registro.publico)
        )
        conn.commit()
        registro.id = cursor.lastrowid
        conn.close()
        return registro

    def total_por_sessao(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT COALESCE(SUM(publico), 0) AS total FROM registros_publico WHERE sessao_id = ?',
            (sessao_id,)
        )
        total = cursor.fetchone()['total']
        conn.close()
        return total

    def total_por_filme(self, filme_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT COALESCE(SUM(rp.publico), 0) AS total
               FROM registros_publico rp
               JOIN sessoes s ON rp.sessao_id = s.id
               WHERE s.filme_id = ?''',
            (filme_id,)
        )
        total = cursor.fetchone()['total']
        conn.close()
        return total

    def total_por_cinema(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT COALESCE(SUM(rp.publico), 0) AS total
               FROM registros_publico rp
               JOIN sessoes s ON rp.sessao_id = s.id
               WHERE s.cinema_id = ?''',
            (cinema_id,)
        )
        total = cursor.fetchone()['total']
        conn.close()
        return total

    def _to_model(self, row):
        return RegistroPublico(row['id'], row['sessao_id'], row['data'], row['publico'])
