class Sessao:
    def __init__(self, id, cinema_id, filme_id, data_hora, sala):
        self.id = id
        self.cinema_id = cinema_id
        self.filme_id = filme_id
        self.data_hora = data_hora
        self.sala = sala

    def __str__(self):
        return f"[{self.id}] Sala {self.sala} – {self.data_hora} (Cinema {self.cinema_id} | Filme {self.filme_id})"
