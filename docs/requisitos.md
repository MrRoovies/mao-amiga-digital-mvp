# Requisitos

## Funcionais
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

## Não funcionais
- **RNF01 Segurança de acesso:** login com perfis (coordenadora e voluntário), senha com hash Argon2id, token de vida curta e bloqueio após 5 falhas.
- **RNF02 OWASP e proteção de dados:** validação no servidor, consultas parametrizadas, escape de saída, erros genéricos, segredos fora do código.
- **RNF03 Hospedagem e desempenho:** primeira carga em até 5 s e reabertura em até 2 s, em Android de entrada com rede 3G lenta.
- **RNF04 Acessibilidade:** área de toque de 44 px ou mais, contraste mínimo de 4,5:1 e alertas com texto, símbolo e cor.
