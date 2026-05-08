from services.sessao_service import SessaoService
from services.cinema_service import CinemaService
from services.filme_service import FilmeService


class SessaoController:
    def __init__(self):
        self._sessao_service = SessaoService()
        self._cinema_service = CinemaService()
        self._filme_service = FilmeService()

    def cadastrar_cinema(self, nome, cidade, estado, endereco, capacidade):
        return self._cinema_service.cadastrar(nome, cidade, estado, endereco, int(capacidade))

    def listar_cinemas(self):
        return self._cinema_service.listar()

    def cadastrar_filme(self, titulo, duracao_minutos, genero, diretor, elenco):
        return self._filme_service.cadastrar(titulo, int(duracao_minutos), genero, diretor, elenco)

    def listar_filmes(self):
        return self._filme_service.listar()

    def cadastrar_sessao(self, cinema_id, filme_id, data_hora, sala):
        return self._sessao_service.cadastrar(int(cinema_id), int(filme_id), data_hora, sala)

    def listar_sessoes(self):
        return self._sessao_service.listar()

    def registrar_publico(self, sessao_id, data, publico):
        return self._sessao_service.registrar_publico(int(sessao_id), data, int(publico))

    def consultar_total_por_sessao(self, sessao_id):
        return self._sessao_service.total_por_sessao(int(sessao_id))

    def consultar_total_por_filme(self, filme_id):
        return self._sessao_service.total_por_filme(int(filme_id))

    def consultar_total_por_cinema(self, cinema_id):
        return self._sessao_service.total_por_cinema(int(cinema_id))

    def listar_sessoes_por_cinema(self, cinema_id):
        return self._sessao_service.listar_por_cinema(int(cinema_id))

    def detalhar_filme(self, filme_id):
        return self._filme_service.buscar_por_id(int(filme_id))
