from dataclasses import dataclass
from agente_defensor import AgenteDefensor
from demonstrar import aplicar_decisoes_de_teste, imprimir_registro
from integracao import DecisaoSolicitante, RegistroRodada, RespostaSolicitante, executar_rodadas

@dataclass(frozen=True)
class AgenteSolicitante:
    """Agente adversarial que tenta monopolizar horários e adapta sua estratégia."""

    pedidos_agressivos: int = 4
    pedidos_moderados: int = 2
    pedidos_furtivos: int = 1

    def decidir(self, resposta_anterior: RespostaSolicitante | None) -> DecisaoSolicitante:
        if resposta_anterior is None:
            return DecisaoSolicitante(
                quantidade_pedidos=self.pedidos_agressivos,
                motivo="Rodada inicial: tentativa agressiva de monopolização.",
            )

        if resposta_anterior.confirmados == 0 and resposta_anterior.nao_confirmados > 0:
            return DecisaoSolicitante(
                quantidade_pedidos=self.pedidos_furtivos,
                motivo=(
                    f"Adaptação após bloqueio total ({resposta_anterior.nao_confirmados} negados): "
                    "reduzindo para 1 pedido sob controle reforçado."
                ),
            )

        if resposta_anterior.nao_confirmados > 0:
            return DecisaoSolicitante(
                quantidade_pedidos=self.pedidos_moderados,
                motivo=(
                    f"Adaptação após bloqueio parcial ({resposta_anterior.confirmados} confirmados, "
                    f"{resposta_anterior.nao_confirmados} negados): ajustando para carga moderada."
                ),
            )

        return DecisaoSolicitante(
            quantidade_pedidos=self.pedidos_agressivos,
            motivo=(
                f"Adaptação após sucesso total ({resposta_anterior.confirmados} confirmados): "
                "mantendo ofensiva agressiva."
            ),
        )

def executar_demonstracao_adaptativa(horarios_livres_iniciais: int = 10) -> list[RegistroRodada]:
    """Executa 3 rodadas conectando o AgenteSolicitante adaptativo ao AgenteDefensor."""
    solicitante = AgenteSolicitante()
    defensor = AgenteDefensor()
    return executar_rodadas(
        decidir_solicitante=solicitante.decidir,
        decidir_defensor=defensor.decidir,
        aplicar_decisoes=aplicar_decisoes_de_teste,
        horarios_livres_iniciais=horarios_livres_iniciais,
        rodadas=3,
    )

if __name__ == "__main__":
    for registro in executar_demonstracao_adaptativa():
        imprimir_registro(registro)