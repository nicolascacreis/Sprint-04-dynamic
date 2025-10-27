from dp_recursivo import controle_estoque_recursivo
from dp_iterativo import controle_estoque_iterativo

def executar_simulacao():
    demanda = [8, 6, 7, 5, 9]
    parametros = dict(
        estoque_maximo=20,
        pedido_maximo=10,
        custo_fixo_pedido=30,
        custo_unitario_pedido=5,
        custo_armazenamento=1,
        custo_falta=15,
        custo_descarte=2
    )

    valor_rec, politica_rec = controle_estoque_recursivo(demanda, **parametros)
    valor_it, politica_it = controle_estoque_iterativo(demanda, **parametros)

    print(f"Custo mínimo (recursivo): {valor_rec}")
    print(f"Custo mínimo (iterativo): {valor_it}")
    print("Política ótima (recursivo):")
    for p in politica_rec:
        print(p)

if __name__ == "__main__":
    executar_simulacao()
