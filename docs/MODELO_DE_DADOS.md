# Modelo de dados resumido

Modelo conceitual, simplificado para a vitrine.

```mermaid
erDiagram
    CONTA ||--o{ CONTATO : tem
    CONTA ||--o{ VISITA : recebe
    CONTA ||--o{ EQUIPAMENTO : usa
    CONTA ||--o{ EXAME_SETOR : realiza
    CONTA ||--o{ OPORTUNIDADE : gera
    CONTA ||--o{ CONTRATO : firma
    CONTA ||--o{ LICITACAO : participa
    CONTA ||--o{ ALTERACAO : registra

    CONTA {
        int id
        string nome
        date proxima_acao
    }
    EQUIPAMENTO {
        string modelo
        string setor
    }
    EXAME_SETOR {
        string setor
        string exame
    }
    OPORTUNIDADE {
        string descricao
        string etapa
    }
    CONTRATO {
        date inicio
        date fim
    }
    ALTERACAO {
        string autor
        datetime quando
        string campo
        string antes
        string depois
    }
```
