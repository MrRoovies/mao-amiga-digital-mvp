# Mão Amiga Digital (MVP)

Aplicativo web instalável (PWA) para controle de estoque com alerta de validade, cadastro de famílias e registro de entregas de cestas, mesmo **sem internet**.

> **Nota:** projeto acadêmico de Projeto de Software (ADS). A Associação Mão Amiga do Jardim Primavera, seus integrantes e os dados são **fictícios**, usados como estudo de caso autorizado pelo professor.

## Problema
Uma associação comunitária que atende cerca de 250 famílias por mês controla estoque, cadastro e escala em cadernos e WhatsApp. Isso causa alimentos vencidos, cestas entregues em duplicidade e dificuldade de prestar contas aos doadores.

## Público
- **Usuários diretos:** coordenadora e voluntários de recepção e estoque (Android, internet instável, incluindo idosos).
- **Beneficiados indiretos:** famílias atendidas, doadores e comunidade.

## ODS
**ODS 2 – Fome Zero e Agricultura Sustentável** (meta 2.1), com apoio da meta 12.3 (redução do desperdício de alimentos).

## Arquitetura e tecnologias
Arquitetura monolítica em camadas, com cliente PWA offline-first.

| Parte | Tecnologia |
|---|---|
| Cliente (padrão principal) | Angular 22, TypeScript, Angular Material, Service Worker |
| Dados locais | Dexie.js (IndexedDB) |
| API | Python 3.14, FastAPI, Pydantic, SQLAlchemy |
| Segurança | PyJWT, Argon2 (argon2-cffi) |
| Banco | PostgreSQL gerenciado |
| Testes | Pytest, Angular CLI |

## Requisitos funcionais
| ID | Prioridade | Descrição |
|---|---|---|
| RF01 | Obrigatório | Registrar entrada de lote com validade |
| RF02 | Obrigatório | Alertar lotes que vencem em até 7 dias |
| RF03 | Obrigatório | Cadastrar e buscar famílias |
| RF04 | Obrigatório | Informar se a família já retirou a cesta no mês |
| RF05 | Obrigatório | Registrar entrega e baixar o estoque |
| RF06 | Obrigatório | Funcionar offline e sincronizar depois |
| RF07 | Desejável | Relatório simples de itens e famílias |
| RF08 | Desejável | Escala de voluntários |

## Protótipo
Telas em [`docs/prototipo`](docs/prototipo): Início, Registrar entrega e Resultado e alertas.

## Estrutura
```
frontend/   # cliente Angular (PWA)
backend/    # API FastAPI
docs/       # documentação e protótipo
```

## Como executar

### Backend (API)
Requer Python 3.12 ou superior.

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload    # API em http://127.0.0.1:8000/saude
python -m pytest                 # roda os testes
```

### Frontend (PWA)
Em construção. Variáveis de ambiente: veja `.env.example`.

## Status
Fase de planejamento e prototipação concluída. Implementação em andamento: API inicial e regra de vencimento (RF02) com testes.

## Autor
Rodrigo da Silva Matheus
