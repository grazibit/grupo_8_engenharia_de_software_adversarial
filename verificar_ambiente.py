from agente_defensor import AgenteDefensor, Decisao
from ambiente import AmbienteAgenda
from demonstrar import decidir_solicitante_de_teste
from integracao import DecisaoSolicitante, RespostaSolicitante, ResultadoRodada, executar_rodadas

ambiente = AmbienteAgenda()
normal = Decisao("normal", "teste")
reforcado = Decisao("reforcado", "teste")

assert ambiente.aplicar_decisoes(10, DecisaoSolicitante(3, ""), normal) == ResultadoRodada(
    6, RespostaSolicitante(3, 0), 1, 0
)
assert ambiente.aplicar_decisoes(10, DecisaoSolicitante(3, ""), reforcado) == ResultadoRodada(
    10, RespostaSolicitante(0, 3), 0, 1
)
assert ambiente.aplicar_decisoes(2, DecisaoSolicitante(3, ""), normal) == ResultadoRodada(
    0, RespostaSolicitante(1, 2), 1, 0
)
assert ambiente.aplicar_decisoes(0, DecisaoSolicitante(3, ""), normal) == ResultadoRodada(
    0, RespostaSolicitante(0, 3), 0, 0
)
assert AmbienteAgenda(limite_solicitante_reforcado=1).aplicar_decisoes(
    10, DecisaoSolicitante(3, ""), reforcado
) == ResultadoRodada(9, RespostaSolicitante(1, 2), 0, 1)

for livres, pedidos, decisao in ((-1, 1, normal), (5, -1, normal), (5, 1, Decisao("outro", ""))):
    try:
        ambiente.aplicar_decisoes(livres, DecisaoSolicitante(pedidos, ""), decisao)
    except ValueError:
        pass
    else:
        raise AssertionError("Entrada inválida aceita.")

agente = AgenteDefensor()
registros = executar_rodadas(
    decidir_solicitante_de_teste, agente.decidir, ambiente.aplicar_decisoes, 10
)
assert [r.horarios_livres_antes for r in registros] == [10, 6, 6]
assert [r.decisao_defensor.modo for r in registros] == ["normal", "reforcado", "reforcado"]
assert registros[1].resposta_anterior == RespostaSolicitante(3, 0)

for r in registros:
    total = r.horarios_livres_antes
    usados = r.resultado.confirmadas_legitimas + r.resultado.resposta_solicitante.confirmados
    assert r.resultado.horarios_livres == total - usados >= 0
print("ambiente ok")
