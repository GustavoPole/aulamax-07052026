from datetime import datetime, timedelta
from database import get_connection
from models.sessao import Sessao

INTERVALO_MINIMO_MINUTOS = 15


class SessaoRepository:
    def save(self, sessao):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO sessoes (cinema_id, filme_id, data_hora, sala) VALUES (?, ?, ?, ?)',
            (sessao.cinema_id, sessao.filme_id, sessao.data_hora, sessao.sala)
        )
        conn.commit()
        sessao.id = cursor.lastrowid
        conn.close()
        return sessao

    def find_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessoes')
        rows = cursor.fetchall()
        conn.close()
        return [self._to_model(r) for r in rows]

    def find_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessoes WHERE id = ?', (id,))
        row = cursor.fetchone()
        conn.close()
        return self._to_model(row) if row else None

    def find_by_cinema(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessoes WHERE cinema_id = ?', (cinema_id,))
        rows = cursor.fetchall()
        conn.close()
        return [self._to_model(r) for r in rows]

    def existe_conflito(self, cinema_id, sala, data_hora_nova, duracao_nova_min):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            '''SELECT s.data_hora, f.duracao_minutos
               FROM sessoes s
               JOIN filmes f ON s.filme_id = f.id
               WHERE s.cinema_id = ? AND s.sala = ?''',
            (cinema_id, sala)
        )
        rows = cursor.fetchall()
        conn.close()

        inicio_nova = datetime.fromisoformat(data_hora_nova)
        fim_nova = inicio_nova + timedelta(minutes=duracao_nova_min + INTERVALO_MINIMO_MINUTOS)

        for row in rows:
            inicio_exist = datetime.fromisoformat(row['data_hora'])
            fim_exist = inicio_exist + timedelta(minutes=row['duracao_minutos'] + INTERVALO_MINIMO_MINUTOS)
            if inicio_nova < fim_exist and fim_nova > inicio_exist:
                return True
        return False

    def _to_model(self, row):
        return Sessao(row['id'], row['cinema_id'], row['filme_id'], row['data_hora'], row['sala'])
