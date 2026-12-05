# Arquitetura

**Padrão:** monolítica em camadas, com cliente PWA offline-first.

| Camada | Responsabilidade | Tecnologia |
|---|---|---|
| Interface | Telas e interação | Angular, Angular Material |
| Regras de negócio | Vencimento próximo, "já retirou no mês", perfis | Serviços Angular e Python |
| Persistência local | Dados e fila de pendências no aparelho | Dexie.js (IndexedDB) |
| API e sincronização | Revalida regras e grava no servidor | FastAPI, Pydantic |
| Banco central | Itens, lotes, famílias, entregas, usuários | PostgreSQL, SQLAlchemy |

## Fluxo central: registrar entrega sem internet
1. A voluntária busca a família na base local.
2. O serviço verifica se já há entrega no mês corrente.
3. Os itens são escolhidos priorizando o lote que vence primeiro.
4. A entrega e a baixa do estoque são gravadas localmente e entram na fila.
5. Ao reconectar, a API revalida a regra, grava no banco e confirma.
