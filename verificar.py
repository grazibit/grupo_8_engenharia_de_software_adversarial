from agente_defensor import AgenteDefensor, Decisao
from agente_solicitante import executar_demonstracao_adaptativa
from ambiente import AmbienteAgenda
from demonstrar import (
    decidir_solicitante_de_teste,
    executar_demonstracao,
)
from integracao import RespostaSolicitante, executar_rodadas


def simular(decidir):
    return [
        (
            registro.numero,
            registro.horarios_livres_antes,
            registro.decisao_defensor.modo,
            registro.resultado.horarios_livres,
            registro.resultado.resposta_solicitante.confirmados,
            registro.resultado.confirmadas_legitimas,
            registro.resultado.pendencias_legitimas,
        )
        for registro in executar_demonstracao(decidir)
    ]


agente = AgenteDefensor()
assert agente.decidir(7).modo == "normal"
assert agente.decidir(6).modo == "reforcado"
assert agente.decidir(5).modo == "reforcado"
assert agente.decidir(8).modo == "normal"
fixo = simular(lambda _: Decisao("normal", "Controle fixo."))
adaptativo = simular(agente.decidir)
assert fixo == [(1, 10, "normal", 6, 3, 1, 0), (2, 6, "normal", 2, 3, 1, 0), (3, 2, "normal", 0, 1, 1, 0)]
assert adaptativo == [(1, 10, "normal", 6, 3, 1, 0), (2, 6, "reforcado", 6, 0, 0, 1), (3, 6, "reforcado", 6, 0, 0, 1)]

mais_horarios = executar_demonstracao(agente.decidir, horarios_livres_iniciais=11)
assert [registro.horarios_livres_antes for registro in mais_horarios] == [11, 7, 3]
assert [registro.decisao_defensor.modo for registro in mais_horarios] == [
    "normal", "normal", "reforcado"
]

respostas_observadas = []


def observar_resposta(resposta):
    respostas_observadas.append(resposta)
    return decidir_solicitante_de_teste(resposta)


executar_rodadas(observar_resposta, agente.decidir, AmbienteAgenda().aplicar_decisoes, 10)
assert respostas_observadas == [None, RespostaSolicitante(3, 0), RespostaSolicitante(0, 3)]

integrado = executar_demonstracao_adaptativa()
assert [r.decisao_defensor.modo for r in integrado] == ["normal", "reforcado", "reforcado"]
assert [r.resultado.horarios_livres for r in integrado] == [5, 5, 5]
assert integrado[2].resposta_anterior == RespostaSolicitante(0, 4)
assert [r.decisao_solicitante.quantidade_pedidos for r in integrado] == [4, 4, 1]

integrado_com_mais_horarios = executar_demonstracao_adaptativa(horarios_livres_iniciais=12)
assert [r.decisao_defensor.modo for r in integrado_com_mais_horarios] == [
    "normal", "normal", "reforcado"
]
assert [r.decisao_solicitante.quantidade_pedidos for r in integrado_com_mais_horarios] == [4, 4, 4]

for nome, resultados in (("fixo", fixo), ("adaptativo", adaptativo)):
    print(nome, resultados)
