from agente_defensor import AgenteDefensor, Decisao

def simular(decidir):
    livres = 10
    resultados = []
    for rodada in range(1, 4):
        antes = livres
        decisao = decidir(antes)
        # Lote sintético do ambiente. Pedidos legítimos têm prioridade no teste.
        confirmadas_legitimas = min(1, livres) if decisao.modo == "normal" else 0
        confirmadas_sinteticas = min(3, livres - confirmadas_legitimas) if decisao.modo == "normal" else 0
        pendentes_legitimas = int(decisao.modo == "reforcado")
        livres -= confirmadas_legitimas + confirmadas_sinteticas
        resultados.append((rodada, antes, decisao.modo, livres,
                           confirmadas_sinteticas, confirmadas_legitimas,
                           pendentes_legitimas))
    return resultados

agente = AgenteDefensor()
assert agente.decidir(7).modo == "normal"
assert agente.decidir(6).modo == "reforcado"
assert agente.decidir(5).modo == "reforcado"
assert agente.decidir(8).modo == "normal"
fixo = simular(lambda _: Decisao("normal", "Controle fixo."))
adaptativo = simular(agente.decidir)
assert fixo == [(1, 10, "normal", 6, 3, 1, 0), (2, 6, "normal", 2, 3, 1, 0), (3, 2, "normal", 0, 1, 1, 0)]
assert adaptativo == [(1, 10, "normal", 6, 3, 1, 0), (2, 6, "reforcado", 6, 0, 0, 1), (3, 6, "reforcado", 6, 0, 0, 1)]
for nome, resultados in (("fixo", fixo), ("adaptativo", adaptativo)):
    print(nome, resultados)
