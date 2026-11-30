from dataclasses import dataclass


@dataclass(frozen=True)
class Decisao:
    modo: str
    motivo: str


@dataclass(frozen=True)
class AgenteDefensor:
    limite_horarios_livres: int = 6

    def decidir(self, horarios_livres: int) -> Decisao:
        if horarios_livres <= self.limite_horarios_livres:
            return Decisao("reforcado", "Disponibilidade no limite ou abaixo.")
        return Decisao("normal", "Disponibilidade acima do limite.")
