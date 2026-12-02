from agente_defensor import AgenteDefensor, Decisao
from demonstrar import (
    aplicar_decisoes_de_teste,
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


executar_rodadas(observar_resposta, agente.decidir, aplicar_decisoes_de_teste, 10)
assert respostas_observadas == [None, RespostaSolicitante(3, 0), RespostaSolicitante(0, 3)]

for nome, resultados in (("fixo", fixo), ("adaptativo", adaptativo)):
    print(nome, resultados)
