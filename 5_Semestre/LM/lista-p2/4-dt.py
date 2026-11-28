"""
Módulo 4 - Exercícios 4.1 (Ganho de Informação / ID3) e 4.2 (Reduced-Error Pruning)
"""
import math


def entropia(pos, neg):
    total = pos + neg
    if total == 0 or pos == 0 or neg == 0:
        return 0.0
    p_pos = pos / total
    p_neg = neg / total
    return -(p_pos * math.log2(p_pos) + p_neg * math.log2(p_neg))


# === EXERCÍCIO 4.1: Ganho de Informação ===
total_s = 12
H_S = entropia(9, 3)

# Histórico de Crédito: Bom (4+, 0-) | Ruim (5+, 3-)
H_hist_bom = entropia(4, 0)
H_hist_ruim = entropia(5, 3)
H_hist_ponderada = (4 / total_s) * H_hist_bom + (8 / total_s) * H_hist_ruim
gain_historico = H_S - H_hist_ponderada

# Garantia de Imóvel: Sim (5+, 1-) | Não (4+, 2-)
H_gar_sim = entropia(5, 1)
H_gar_nao = entropia(4, 2)
H_gar_ponderada = (6 / total_s) * H_gar_sim + (6 / total_s) * H_gar_nao
gain_garantia = H_S - H_gar_ponderada

raiz_id3 = "Histórico de Crédito" if gain_historico > gain_garantia else "Garantia de Imóvel"

print("\nCalculo do Ganho de Informação")
print(f"Entropy(S):                   {H_S:.4f} bits")
print(f"Gain(S, Histórico de Crédito): {gain_historico:.4f} bits")
print(f"Gain(S, Garantia de Imóvel):   {gain_garantia:.4f} bits")
print(f"Atributo Raiz escolhido (ID3): {raiz_id3}")

# === EXERCÍCIO 4.2: Reduced-Error Pruning ===
total_validacao = 60
erros_antes = 12
erros_n7_antes = 4
erros_n7_depois = 1

erros_depois = erros_antes - erros_n7_antes + erros_n7_depois
acc_antes = (total_validacao - erros_antes) / total_validacao
acc_depois = (total_validacao - erros_depois) / total_validacao

decisao = "PODAR o nó N7" if erros_depois <= erros_antes else "MANTER o nó N7"

print("\nPoda por Redução de Erro")
print(f"Antes da poda:  {erros_antes} erros | Acurácia validação = {acc_antes * 100:.2f}%")
print(f"Depois da poda: {erros_depois} erros  | Acurácia validação = {acc_depois * 100:.2f}%")
print(f"Decisão técnica do algoritmo: {decisao}")