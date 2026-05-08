class Filme:
    def __init__(self, id, titulo, duracao_minutos, genero, diretor, elenco):
        self.id = id
        self.titulo = titulo
        self.duracao_minutos = duracao_minutos
        self.genero = genero
        self.diretor = diretor
        self.elenco = elenco

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.genero}, {self.duracao_minutos}min) – Dir: {self.diretor}"
