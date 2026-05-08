from models.cinema import Cinema
from repositories.cinema_repository import CinemaRepository


class CinemaService:
    def __init__(self):
        self._repo = CinemaRepository()

    def cadastrar(self, nome, cidade, estado, endereco, capacidade):
        if capacidade <= 0:
            raise ValueError("Capacidade deve ser maior que zero.")
        cinema = Cinema(None, nome, cidade, estado, endereco, capacidade)
        return self._repo.save(cinema)

    def listar(self):
        return self._repo.find_all()

    def buscar_por_id(self, id):
        cinema = self._repo.find_by_id(id)
        if not cinema:
            raise ValueError(f"Cinema com id {id} não encontrado.")
        return cinema
