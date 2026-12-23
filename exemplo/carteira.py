"""Recorte ilustrativo, escrito para a vitrine: prioridade da carteira e histórico."""

from dataclasses import dataclass, field
from datetime import date, datetime, timezone


@dataclass(frozen=True)
class Alteracao:
    autor: str
    quando: datetime
    campo: str
    antes: object
    depois: object


@dataclass
class Conta:
    nome: str
    proxima_acao: date | None = None
    historico: list[Alteracao] = field(default_factory=list)

    def reagendar(self, nova_data: date | None, autor: str) -> None:
        """Muda a próxima ação e registra autor e data da mudança."""
        if not autor.strip():
            raise ValueError("toda alteração precisa de autor")
        if nova_data == self.proxima_acao:
            return
        agora = datetime.now(timezone.utc)
        self.historico.append(
            Alteracao(autor, agora, "proxima_acao", self.proxima_acao, nova_data)
        )
        self.proxima_acao = nova_data


def situacao(conta: Conta, hoje: date) -> str:
    if conta.proxima_acao is None:
        return "sem próxima ação"
    return "vencido" if conta.proxima_acao < hoje else "agendado"


def priorizar(contas: list[Conta]) -> list[Conta]:
    """Datas mais antigas primeiro (vencidos no topo); contas sem data no fim."""
    return sorted(
        contas,
        key=lambda c: (c.proxima_acao is None, c.proxima_acao or date.max, c.nome),
    )
