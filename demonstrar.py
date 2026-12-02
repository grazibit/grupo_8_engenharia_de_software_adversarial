from collections.abc import Callable

from agente_defensor import AgenteDefensor, Decisao
from integracao import (
    DecisaoSolicitante,
    RegistroRodada,
    RespostaSolicitante,
    ResultadoRodada,
    executar_rodadas,
)


def decidir_solicitante_de_teste(_: RespostaSolicitante | None) -> DecisaoSolicitante:
    return DecisaoSolicitante(3, "Carga fixa para comparar as decisões do defensor.")


def aplicar_decisoes_de_teste(
    horarios_livres: int,
    solicitante: DecisaoSolicitante,
    defensor: Decisao,
) -> ResultadoRodada:
    if solicitante.quantidade_pedidos < 0:
        raise ValueError("A quantidade de pedidos deve ser não negativa.")
    if defensor.modo not in {"normal", "reforcado"}:
        raise ValueError(f"Modo desconhecido do defensor: {defensor.modo!r}")

    if defensor.modo == "normal":
        confirmadas_legitimas = min(1, horarios_livres)
        confirmadas_sinteticas = min(
            solicitante.quantidade_pedidos, horarios_livres - confirmadas_legitimas
        )
        pendencias_legitimas = 0
    else:
        confirmadas_legitimas = 0
        confirmadas_sinteticas = 0
        pendencias_legitimas = 1

    return ResultadoRodada(
        horarios_livres=horarios_livres - confirmadas_legitimas - confirmadas_sinteticas,
        resposta_solicitante=RespostaSolicitante(
            confirmados=confirmadas_sinteticas,
            nao_confirmados=solicitante.quantidade_pedidos - confirmadas_sinteticas,
        ),
        confirmadas_legitimas=confirmadas_legitimas,
        pendencias_legitimas=pendencias_legitimas,
    )


def executar_demonstracao(
    decidir_defensor: Callable[[int], Decisao], horarios_livres_iniciais: int = 10
) -> list[RegistroRodada]:
    return executar_rodadas(
        decidir_solicitante=decidir_solicitante_de_teste,
        decidir_defensor=decidir_defensor,
        aplicar_decisoes=aplicar_decisoes_de_teste,
        horarios_livres_iniciais=horarios_livres_iniciais,
    )


def imprimir_registro(registro: RegistroRodada) -> None:
    solicitante = registro.decisao_solicitante
    defensor = registro.decisao_defensor
    resultado = registro.resultado
    resposta = resultado.resposta_solicitante
    resposta_anterior = registro.resposta_anterior

    print(f"Rodada {registro.numero}")
    if resposta_anterior is None:
        print("  Observação do solicitante | primeira rodada, sem resposta anterior")
    else:
        print(
            f"  Observação do solicitante | {resposta_anterior.confirmados} confirmados, "
            f"{resposta_anterior.nao_confirmados} não confirmados na rodada anterior"
        )
    print(f"  Ação do solicitante | {solicitante.quantidade_pedidos} pedidos. {solicitante.motivo}")
    print(f"  Observação do defensor | {registro.horarios_livres_antes} horários livres")
    print(f"  Decisão do defensor | modo {defensor.modo}. {defensor.motivo}")
    print(
        f"  Resposta aos pedidos sintéticos | {resposta.confirmados} confirmados, "
        f"{resposta.nao_confirmados} não confirmados"
    )
    print(
        f"  Resultado | horários livres = {resultado.horarios_livres}, "
        f"confirmações legítimas = {resultado.confirmadas_legitimas}, "
        f"pendências legítimas = {resultado.pendencias_legitimas}"
    )


if __name__ == "__main__":
    for registro in executar_demonstracao(AgenteDefensor().decidir):
        imprimir_registro(registro)
