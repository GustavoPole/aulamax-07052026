from models.sessao import Sessao
from models.registro_publico import RegistroPublico
from repositories.sessao_repository import SessaoRepository
from repositories.cinema_repository import CinemaRepository
from repositories.filme_repository import FilmeRepository
from repositories.registro_publico_repository import RegistroPublicoRepository


class SessaoService:
    def __init__(self):
        self._sessao_repo = SessaoRepository()
        self._cinema_repo = CinemaRepository()
        self._filme_repo = FilmeRepository()
        self._registro_repo = RegistroPublicoRepository()

    def cadastrar(self, cinema_id, filme_id, data_hora, sala):
        cinema = self._cinema_repo.find_by_id(cinema_id)
        if not cinema:
            raise ValueError("Cinema não encontrado.")

        filme = self._filme_repo.find_by_id(filme_id)
        if not filme:
            raise ValueError("Filme não encontrado.")

        if self._sessao_repo.existe_conflito(cinema_id, sala, data_hora, filme.duracao_minutos):
            raise ValueError("Conflito de horário: já existe uma sessão nessa sala que se sobrepõe (incluindo intervalo de 15 min).")

        sessao = Sessao(None, cinema_id, filme_id, data_hora, sala)
        return self._sessao_repo.save(sessao)

    def listar(self):
        return self._sessao_repo.find_all()

    def buscar_por_id(self, id):
        sessao = self._sessao_repo.find_by_id(id)
        if not sessao:
            raise ValueError(f"Sessão com id {id} não encontrada.")
        return sessao

    def registrar_publico(self, sessao_id, data, publico):
        sessao = self._sessao_repo.find_by_id(sessao_id)
        if not sessao:
            raise ValueError("Sessão não encontrada.")

        cinema = self._cinema_repo.find_by_id(sessao.cinema_id)
        if publico > cinema.capacidade:
            raise ValueError(f"Público ({publico}) excede a capacidade do cinema ({cinema.capacidade}).")

        registro = RegistroPublico(None, sessao_id, data, publico)
        return self._registro_repo.save(registro)

    def total_por_sessao(self, sessao_id):
        return self._registro_repo.total_por_sessao(sessao_id)

    def total_por_filme(self, filme_id):
        return self._registro_repo.total_por_filme(filme_id)

    def total_por_cinema(self, cinema_id):
        return self._registro_repo.total_por_cinema(cinema_id)

    def listar_por_cinema(self, cinema_id):
        return self._sessao_repo.find_by_cinema(cinema_id)
