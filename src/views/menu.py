from controllers.sessao_controller import SessaoController

ctrl = SessaoController()


def _input(prompt):
    return input(prompt).strip()


def cadastrar_cinema():
    print("\n-- Cadastrar Cinema --")
    nome = _input("Nome: ")
    cidade = _input("Cidade: ")
    estado = _input("Estado (UF): ")
    endereco = _input("Endereço: ")
    capacidade = _input("Capacidade: ")
    try:
        c = ctrl.cadastrar_cinema(nome, cidade, estado, endereco, capacidade)
        print(f"Cinema cadastrado com sucesso! ID: {c.id}")
    except ValueError as e:
        print(f"Erro: {e}")


def listar_cinemas():
    print("\n-- Cinemas Cadastrados --")
    cinemas = ctrl.listar_cinemas()
    if not cinemas:
        print("Nenhum cinema cadastrado.")
    for c in cinemas:
        print(c)


def cadastrar_filme():
    print("\n-- Cadastrar Filme --")
    titulo = _input("Título: ")
    duracao = _input("Duração (minutos): ")
    genero = _input("Gênero: ")
    diretor = _input("Diretor: ")
    elenco = _input("Elenco (nomes separados por vírgula): ")
    try:
        f = ctrl.cadastrar_filme(titulo, duracao, genero, diretor, elenco)
        print(f"Filme cadastrado com sucesso! ID: {f.id}")
    except ValueError as e:
        print(f"Erro: {e}")


def listar_filmes():
    print("\n-- Filmes Cadastrados --")
    filmes = ctrl.listar_filmes()
    if not filmes:
        print("Nenhum filme cadastrado.")
    for f in filmes:
        print(f)


def detalhar_filme():
    print("\n-- Detalhes do Filme --")
    id = _input("ID do filme: ")
    try:
        f = ctrl.detalhar_filme(id)
        print(f"\nTítulo   : {f.titulo}")
        print(f"Gênero   : {f.genero}")
        print(f"Duração  : {f.duracao_minutos} min")
        print(f"Diretor  : {f.diretor}")
        print(f"Elenco   : {f.elenco}")
    except ValueError as e:
        print(f"Erro: {e}")


def cadastrar_sessao():
    print("\n-- Cadastrar Sessão --")
    listar_cinemas()
    cinema_id = _input("ID do cinema: ")
    listar_filmes()
    filme_id = _input("ID do filme: ")
    data_hora = _input("Data e hora (AAAA-MM-DD HH:MM): ")
    sala = _input("Sala: ")
    try:
        s = ctrl.cadastrar_sessao(cinema_id, filme_id, data_hora, sala)
        print(f"Sessão cadastrada com sucesso! ID: {s.id}")
    except ValueError as e:
        print(f"Erro: {e}")


def listar_sessoes():
    print("\n-- Sessões Cadastradas --")
    sessoes = ctrl.listar_sessoes()
    if not sessoes:
        print("Nenhuma sessão cadastrada.")
    for s in sessoes:
        print(s)


def registrar_publico():
    print("\n-- Registrar Público da Sessão --")
    listar_sessoes()
    sessao_id = _input("ID da sessão: ")
    data = _input("Data do registro (AAAA-MM-DD): ")
    publico = _input("Número de espectadores: ")
    try:
        r = ctrl.registrar_publico(sessao_id, data, publico)
        print(f"Público registrado com sucesso! ID do registro: {r.id}")
    except ValueError as e:
        print(f"Erro: {e}")


def consultar_publico():
    print("\n-- Consultar Público --")
    print("1. Por sessão")
    print("2. Por filme")
    print("3. Por cinema")
    opcao = _input("Escolha: ")

    try:
        if opcao == "1":
            listar_sessoes()
            sid = _input("ID da sessão: ")
            total = ctrl.consultar_total_por_sessao(sid)
            print(f"Total de público na sessão {sid}: {total} espectadores")
        elif opcao == "2":
            listar_filmes()
            fid = _input("ID do filme: ")
            total = ctrl.consultar_total_por_filme(fid)
            print(f"Total de público do filme {fid}: {total} espectadores")
        elif opcao == "3":
            listar_cinemas()
            cid = _input("ID do cinema: ")
            total = ctrl.consultar_total_por_cinema(cid)
            print(f"Total de público no cinema {cid}: {total} espectadores")
        else:
            print("Opção inválida.")
    except ValueError as e:
        print(f"Erro: {e}")


def filmes_em_cartaz():
    print("\n-- Filmes em Cartaz por Cinema --")
    listar_cinemas()
    cid = _input("ID do cinema: ")
    try:
        sessoes = ctrl.listar_sessoes_por_cinema(cid)
        if not sessoes:
            print("Nenhuma sessão encontrada para este cinema.")
        else:
            filme_ids = {s.filme_id for s in sessoes}
            for fid in filme_ids:
                f = ctrl.detalhar_filme(fid)
                print(f)
    except ValueError as e:
        print(f"Erro: {e}")


MENU = [
    ("Cadastrar Cinema", cadastrar_cinema),
    ("Listar Cinemas", listar_cinemas),
    ("Cadastrar Filme", cadastrar_filme),
    ("Listar Filmes", listar_filmes),
    ("Consultar Detalhes do Filme", detalhar_filme),
    ("Cadastrar Sessão", cadastrar_sessao),
    ("Listar Sessões", listar_sessoes),
    ("Registrar Público da Sessão", registrar_publico),
    ("Consultar Total de Público", consultar_publico),
    ("Filmes em Cartaz por Cinema", filmes_em_cartaz),
]


def exibir_menu():
    print("\n========= Sistema de Rede de Cinemas =========")
    for i, (label, _) in enumerate(MENU, 1):
        print(f"  {i:>2}. {label}")
    print("   0. Sair")
    print("==============================================")


def run():
    while True:
        exibir_menu()
        opcao = _input("Opção: ")
        if opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break
        try:
            idx = int(opcao) - 1
            if 0 <= idx < len(MENU):
                MENU[idx][1]()
            else:
                print("Opção inválida.")
        except ValueError:
            print("Digite um número válido.")
