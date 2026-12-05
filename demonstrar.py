from collections.abc import Callable

from agente_defensor import Decisao
from agente_solicitante import executar_demonstracao_adaptativa
from ambiente import AmbienteAgenda
from integracao import (
    DecisaoSolicitante,
    RegistroRodada,
    RespostaSolicitante,
    executar_rodadas,
)


def decidir_solicitante_de_teste(_: RespostaSolicitante | None) -> DecisaoSolicitante:
    return DecisaoSolicitante(3, "Carga fixa para comparar as decisões do defensor.")


def executar_demonstracao(
    decidir_defensor: Callable[[int], Decisao], horarios_livres_iniciais: int = 10
) -> list[RegistroRodada]:
    return executar_rodadas(
        decidir_solicitante=decidir_solicitante_de_teste,
        decidir_defensor=decidir_defensor,
        aplicar_decisoes=AmbienteAgenda().aplicar_decisoes,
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
    print(f"  Ação do solicitante | pedidos = {solicitante.quantidade_pedidos}. {solicitante.motivo}")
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
    for registro in executar_demonstracao_adaptativa():
        imprimir_registro(registro)
