"""
Módulo 5 - Exercício 5.1: Avaliação de Modelos por Custo Operacional Real
"""

# Parâmetros do lote operacional
P_fraudes = 100
N_legitimas = 9900
custo_fn_unit = 500.00  # Fraude não detectada
custo_fp_unit = 20.00   # Bloqueio indevido

modelos = {
    "Modelo A (Árvore de Decisão Podada)": {"tpr": 0.80, "fpr": 0.02},
    "Modelo B (k-NN Normalizado)":         {"tpr": 0.95, "fpr": 0.08},
}

print("\nAvaliação de Modelos por Custo Operacional\n")

custos_totais = {}
for nome, metricas in modelos.items():
    vp = round(metricas["tpr"] * P_fraudes)
    fn = P_fraudes - vp
    fp = round(metricas["fpr"] * N_legitimas)
    vn = N_legitimas - fp

    custo_fn = fn * custo_fn_unit
    custo_fp = fp * custo_fp_unit
    custo_total = custo_fn + custo_fp
    custos_totais[nome] = custo_total

    print(f"{nome}")
    print(f"  Matriz de Confusão -> VP: {vp} | FN: {fn} | FP: {fp} | VN: {vn}")
    print(f"  Custo FN: R$ {custo_fn:,.2f} | Custo FP: R$ {custo_fp:,.2f}")
    print(f"  Custo Financeiro Total: R$ {custo_total:,.2f}\n")

melhor_modelo = min(custos_totais, key=custos_totais.get)
economia = max(custos_totais.values()) - min(custos_totais.values())

print("-" * 55)
print("Maior Recall (TPR): Modelo B (k-NN Normalizado) -> 95%")
print(f"Melhor modelo para produção (menor custo): {melhor_modelo}")
print(f"Economia por lote de 10.000 transações: R$ {economia:,.2f}")