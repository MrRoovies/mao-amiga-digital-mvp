# Modelo de dados

IDs são UUID gerados no aparelho, para evitar conflitos no registro offline.

| Entidade | Atributos principais | Relacionamentos |
|---|---|---|
| usuarios | nome, perfil (coordenadora/voluntario), senha_hash, ativo | registra muitas entregas |
| familias | nome_responsavel, bairro, qtd_pessoas, telefone (opcional), ativa | recebe muitas entregas |
| itens | nome, categoria, unidade | possui muitos lotes |
| lotes | item_id, quantidade_atual, data_validade, data_entrada, doador | pertence a um item |
| entregas | familia_id, usuario_id, data_hora, mes_referencia, autorizada_por, sincronizada | tem muitos entrega_itens |
| entrega_itens | entrega_id, lote_id, quantidade | liga entregas e lotes |

## Regras essenciais
- Uma entrega por família por mês; exceção só com autorização da coordenadora.
- `quantidade_atual` nunca fica negativa.
- Lote vencido não pode ser entregue.
- Minimização de dados: sem CPF, renda ou documentos.
