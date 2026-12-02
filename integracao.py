from collections.abc import Callable
from dataclasses import dataclass

from agente_defensor import Decisao


@dataclass(frozen=True)
class DecisaoSolicitante:
    quantidade_pedidos: int
    motivo: str


@dataclass(frozen=True)
class RespostaSolicitante:
    confirmados: int
    nao_confirmados: int


@dataclass(frozen=True)
class ResultadoRodada:
    horarios_livres: int
    resposta_solicitante: RespostaSolicitante
    confirmadas_legitimas: int
    pendencias_legitimas: int


@dataclass(frozen=True)
class RegistroRodada:
    numero: int
    horarios_livres_antes: int
    resposta_anterior: RespostaSolicitante | None
    decisao_solicitante: DecisaoSolicitante
    decisao_defensor: Decisao
    resultado: ResultadoRodada


def executar_rodadas(
    decidir_solicitante: Callable[[RespostaSolicitante | None], DecisaoSolicitante],
    decidir_defensor: Callable[[int], Decisao],
    aplicar_decisoes: Callable[[int, DecisaoSolicitante, Decisao], ResultadoRodada],
    horarios_livres_iniciais: int,
    rodadas: int = 3,
) -> list[RegistroRodada]:
    """Executa os módulos e devolve as observações e decisões de cada rodada."""
    if horarios_livres_iniciais < 0:
        raise ValueError("O número inicial de horários livres deve ser não negativo.")
    if rodadas < 1:
        raise ValueError("A execução precisa ter pelo menos uma rodada.")

    horarios_livres = horarios_livres_iniciais
    resposta_anterior = None
    registros = []
    for numero in range(1, rodadas + 1):
        decisao_solicitante = decidir_solicitante(resposta_anterior)
        decisao_defensor = decidir_defensor(horarios_livres)
        resultado = aplicar_decisoes(horarios_livres, decisao_solicitante, decisao_defensor)
        registros.append(
            RegistroRodada(
                numero=numero,
                horarios_livres_antes=horarios_livres,
                resposta_anterior=resposta_anterior,
                decisao_solicitante=decisao_solicitante,
                decisao_defensor=decisao_defensor,
                resultado=resultado,
            )
        )
        horarios_livres = resultado.horarios_livres
        resposta_anterior = resultado.resposta_solicitante

    return registros
