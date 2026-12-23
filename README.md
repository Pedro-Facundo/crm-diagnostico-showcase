# CRM para gestão de carteira em diagnóstico laboratorial

CRM próprio para gerir uma carteira de laboratórios e hospitais no segmento de diagnóstico in vitro. Reúne numa tela só contatos, visitas, equipamentos instalados, exames por setor, oportunidades, contratos e licitações de cada conta. A carteira é priorizada por próxima ação e por follow-up vencido, e cada alteração fica registrada com autor e data.

> *A CRM for managing a portfolio of laboratories and hospitals in the in-vitro diagnostics segment. This public repository is a sanitized showcase: the production system and its data are private, and every example here is made up.*

## A conta numa tela

| Bloco | O que mostra |
| --- | --- |
| Contatos | quem procurar e em qual papel |
| Visitas | o que foi feito e o que ficou combinado |
| Equipamentos instalados | o que está em cada setor |
| Exames por setor | perfil de uso da conta |
| Oportunidades | o que está em negociação e a próxima ação |
| Contratos | vigência e renovação |
| Licitações | processos ligados à conta |

## Priorização da carteira

1. Follow-up vencido, do mais atrasado para o mais recente.
2. Próxima ação marcada, da mais próxima para a mais distante.
3. Conta sem próxima ação, para não ficar esquecida.

## Arquitetura

Veja [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md) e [`docs/MODELO_DE_DADOS.md`](docs/MODELO_DE_DADOS.md).

## Recorte de código

[`exemplo/carteira.py`](exemplo/carteira.py) mostra a priorização e o registro de alterações. Foi reescrito do zero para esta vitrine, usa só a biblioteca padrão do Python e dados inventados.

```bash
python -m unittest discover -s exemplo -v
```

## O que não está aqui

Código de produção, regras de negócio, dados de contas e infraestrutura. Comentários são bem-vindos em [Issues](../../issues).

## Licença

Proprietário, aberto para leitura e avaliação. Veja [`LICENSE`](LICENSE).
