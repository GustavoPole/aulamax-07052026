# Especificação de Requisitos e Regras de Negócio – Rede de Cinemas

Este documento descreve as funcionalidades e restrições do sistema de gestão para uma rede de cinemas, garantindo o controlo de inventário (filmes), infraestrutura (cinemas/salas) e métricas de desempenho (público).

---

## 1. Requisitos Funcionais (RF)

Os requisitos funcionais definem as ações que o sistema deve ser capaz de executar.

| ID | Requisito | Descrição |
|:---|:---|:---|
| **RF01** | **Gestão de Cinemas** | O sistema deve permitir o registo de unidades de cinema, incluindo: Nome, Morada Completa, Cidade, Distrito/Estado e Capacidade Total. |
| **RF02** | **Gestão de Filmes** | O sistema deve permitir o registo do catálogo de filmes com: Título, Duração (em minutos), Género, Diretor e Elenco. |
| **RF03** | **Agendamento de Sessões** | O sistema deve permitir criar sessões, vinculando um filme a um cinema e a uma sala específica, com definição de data e hora de início. |
| **RF04** | **Registo de Bilheteira** | O sistema deve permitir a introdução diária do número de espectadores (público) para cada sessão realizada. |
| **RF05** | **Relatórios de Audiência** | O sistema deve gerar relatórios consolidados de público total por: <br>1. Sessão individual;<br>2. Filme (soma de todas as sessões);<br>3. Cinema (soma de todas as salas da unidade). |
| **RF06** | **Consulta de Cartaz** | O sistema deve listar todos os filmes que possuem sessões ativas para um determinado cinema selecionado. |
| **RF07** | **Consulta de Ficha Técnica** | O sistema deve permitir a consulta detalhada de informações sobre o género, diretor e elenco de qualquer filme registado. |

---

## 2. Regras de Negócio (RN)

As regras de negócio definem as restrições e a lógica operacional que o sistema deve impor.

| ID | Regra | Descrição |
|:---|:---|:---|
| **RN01** | **Precedência de Registo** | Uma sessão só pode ser criada se o cinema (e a respetiva sala) e o filme já estiverem previamente registados no sistema. |
| **RN02** | **Intervalo Operacional** | Deve existir um intervalo mínimo de **15 minutos** entre o fim de uma sessão e o início da sessão seguinte na mesma sala (tempo destinado a limpeza e circulação). |
| **RN03** | **Lotação Máxima** | O número de espectadores registado numa sessão (RF04) não pode, em circunstância alguma, exceder a capacidade máxima da sala/cinema definida no RF01. |
| **RN04** | **Conflito de Horários** | O sistema deve impedir o agendamento de duas sessões simultâneas na mesma sala do mesmo cinema. |
| **RN05** | **Cálculo de Duração** | O horário de término de uma sessão é calculado automaticamente através da fórmula: `Hora de