"""Versão recursiva com memorização para controle de estoque hospitalar"""
from functools import lru_cache

def controle_estoque_recursivo(demanda_diaria, estoque_maximo, pedido_maximo,
                               custo_fixo_pedido, custo_unitario_pedido,
                               custo_armazenamento, custo_falta, custo_descarte,
                               estoque_inicial=0):
    dias = len(demanda_diaria)

    @lru_cache(maxsize=None)
    def custo_total(dia, estoque_atual):
        if dia == dias:
            return custo_descarte * estoque_atual, []

        melhor_custo = float('inf')
        melhor_acao = None

        for pedido in range(pedido_maximo + 1):
            custo_pedido = (custo_fixo_pedido if pedido > 0 else 0) + custo_unitario_pedido * pedido
            disponivel = estoque_atual + pedido
            atendido = min(disponivel, demanda_diaria[dia])
            proximo_estoque = min(estoque_maximo, disponivel - atendido)

            custo_armazenado = custo_armazenamento * proximo_estoque
            custo_faltante = custo_falta * max(0, demanda_diaria[dia] - disponivel)

            custo_futuro, politica_futura = custo_total(dia + 1, proximo_estoque)
            custo_atual = custo_pedido + custo_armazenado + custo_faltante + custo_futuro

            if custo_atual < melhor_custo:
                melhor_custo = custo_atual
                melhor_acao = (pedido, atendido, proximo_estoque, politica_futura)

        pedido, atendido, proximo_estoque, politica_futura = melhor_acao
        return melhor_custo, [(dia, estoque_atual, pedido, atendido, proximo_estoque)] + politica_futura

    valor, politica = custo_total(0, estoque_inicial)
    return valor, politica
