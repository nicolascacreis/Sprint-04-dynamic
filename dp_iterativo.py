"""Versão iterativa (bottom-up) para controle de estoque hospitalar"""

def controle_estoque_iterativo(demanda_diaria, estoque_maximo, pedido_maximo,
                               custo_fixo_pedido, custo_unitario_pedido,
                               custo_armazenamento, custo_falta, custo_descarte,
                               estoque_inicial=0):
    dias = len(demanda_diaria)
    dp = [[float('inf')] * (estoque_maximo + 1) for _ in range(dias + 1)]
    acao = [[None] * (estoque_maximo + 1) for _ in range(dias)]

    for estoque in range(estoque_maximo + 1):
        dp[dias][estoque] = custo_descarte * estoque

    for dia in range(dias - 1, -1, -1):
        for estoque in range(estoque_maximo + 1):
            melhor_custo = float('inf')
            melhor_pedido = None
            for pedido in range(pedido_maximo + 1):
                custo_pedido = (custo_fixo_pedido if pedido > 0 else 0) + custo_unitario_pedido * pedido
                disponivel = estoque + pedido
                atendido = min(disponivel, demanda_diaria[dia])
                proximo_estoque = min(estoque_maximo, disponivel - atendido)

                custo_armazenado = custo_armazenamento * proximo_estoque
                custo_faltante = custo_falta * max(0, demanda_diaria[dia] - disponivel)

                custo_total = custo_pedido + custo_armazenado + custo_faltante + dp[dia + 1][proximo_estoque]
                if custo_total < melhor_custo:
                    melhor_custo = custo_total
                    melhor_pedido = pedido

            dp[dia][estoque] = melhor_custo
            acao[dia][estoque] = melhor_pedido

    estoque = estoque_inicial
    politica = []
    for dia in range(dias):
        pedido = acao[dia][estoque]
        disponivel = estoque + pedido
        atendido = min(disponivel, demanda_diaria[dia])
        proximo_estoque = min(estoque_maximo, disponivel - atendido)
        politica.append((dia, estoque, pedido, atendido, proximo_estoque, dp[dia][estoque]))
        estoque = proximo_estoque

    return dp[0][estoque_inicial], politica
