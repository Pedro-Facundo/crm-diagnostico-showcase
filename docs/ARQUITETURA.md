# Arquitetura conceitual

```mermaid
flowchart LR
    U[Usuário] --> T[Tela única da conta]
    T --> A[Aplicação]
    A --> P{Permissão}
    P -->|autorizado| D[(Dados da carteira)]
    A --> F[Fila de prioridades]
    D --> F
    A --> H[(Histórico<br/>autor, data, antes e depois)]
```

## Decisões

- **A conta é o centro.** Contatos, visitas, equipamentos, oportunidades, contratos e licitações apontam para ela.
- **Prioridade calculada, não digitada.** A ordem sai da próxima ação e da data atual.
- **Histórico só recebe inclusões.** Uma correção é um novo registro, com autor e data.
