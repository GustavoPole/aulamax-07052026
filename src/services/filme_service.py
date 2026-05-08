from models.filme import Filme
from repositories.filme_repository import FilmeRepository


class FilmeService:
    def __init__(self):
        self._repo = FilmeRepository()

    def cadastrar(self, titulo, duracao_minutos, genero, diretor, elenco):
        if duracao_minutos <= 0:
            raise ValueError("Duração deve ser maior que zero.")
        filme = Filme(None, titulo, duracao_minutos, genero, diretor, elenco)
        return self._repo.save(filme)

    def listar(self):
        return self._repo.find_all()

    def buscar_por_id(self, id):
        filme = self._repo.find_by_id(id)
        if not filme:
            raise ValueError(f"Filme com id {id} não encontrado.")
        return filme
