from dataclasses import dataclass

from agente_defensor import Decisao
from integracao import DecisaoSolicitante, RespostaSolicitante, ResultadoRodada

MODOS_VALIDOS = ("normal", "reforcado")


@dataclass(frozen=True)
class AmbienteAgenda:
    """Agenda com horários finitos disputada por pacientes legítimos e um solicitante adversarial.

    O estado da agenda é o número de horários livres, recebido a cada rodada.
    Em cada rodada o paciente legítimo envia `pedidos_legitimos` pedidos e é atendido primeiro.
    """

    pedidos_legitimos: int = 1
    limite_solicitante_reforcado: int = 0

    def aplicar_decisoes(
        self,
        horarios_livres: int,
        solicitante: DecisaoSolicitante,
        defensor: Decisao,
    ) -> ResultadoRodada:
        self._validar(horarios_livres, solicitante, defensor)

        if defensor.modo == "normal":
            legitimas = min(self.pedidos_legitimos, horarios_livres)
            do_solicitante = min(solicitante.quantidade_pedidos, horarios_livres - legitimas)
            pendencias = 0
        else:
            legitimas = 0
            do_solicitante = min(
                solicitante.quantidade_pedidos,
                self.limite_solicitante_reforcado,
                horarios_livres,
            )
            pendencias = min(self.pedidos_legitimos, horarios_livres)

        return ResultadoRodada(
            horarios_livres=horarios_livres - legitimas - do_solicitante,
            resposta_solicitante=RespostaSolicitante(
                confirmados=do_solicitante,
                nao_confirmados=solicitante.quantidade_pedidos - do_solicitante,
            ),
            confirmadas_legitimas=legitimas,
            pendencias_legitimas=pendencias,
        )

    @staticmethod
    def _validar(horarios_livres: int, solicitante: DecisaoSolicitante, defensor: Decisao) -> None:
        if horarios_livres < 0:
            raise ValueError("O número de horários livres deve ser não negativo.")
        if solicitante.quantidade_pedidos < 0:
            raise ValueError("A quantidade de pedidos deve ser não negativa.")
        if defensor.modo not in MODOS_VALIDOS:
            raise ValueError(f"Modo desconhecido do defensor: {defensor.modo!r}")
