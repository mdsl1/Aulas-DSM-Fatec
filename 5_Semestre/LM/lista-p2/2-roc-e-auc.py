"""
Módulo 2 - Exercício 2.1: Construção da Curva ROC e Cálculo do AUC
"""
import numpy as np

# Dados do exercício (P = 4 positivos reais, N = 4 negativos reais)
y_true = np.array([1, 1, 0, 1, 1, 0, 0, 0])
probs = np.array([0.95, 0.85, 0.75, 0.65, 0.45, 0.35, 0.20, 0.10])

# Limiares de corte (1.00 representa > 0,95; 0.10 representa <= 0,10)
limiares = [
    ("> 0,95", 1.00),
    ("0,90",   0.90),
    ("0,80",   0.80),
    ("0,70",   0.70),
    ("0,50",   0.50),
    ("0,40",   0.40),
    ("0,30",   0.30),
    ("0,15",   0.15),
    ("<= 0,10", 0.10),
]

P = np.sum(y_true == 1)
N = np.sum(y_true == 0)

tprs = []
fprs = []

print("\nTabela de Limiares:")
print(f"{'Limiar':>8} | {'VP':>2} | {'FP':>2} | {'TPR':>6} | {'FPR':>6}")
print("-" * 36)

for rotulo, theta in limiares:
    # Predição é +1 se probabilidade estimada >= limiar
    preds = (probs >= theta).astype(int)
    vp = int(np.sum((preds == 1) & (y_true == 1)))
    fp = int(np.sum((preds == 1) & (y_true == 0)))
    tpr = vp / P
    fpr = fp / N

    tprs.append(tpr)
    fprs.append(fpr)
    print(f"{rotulo:>8} | {vp:2d} | {fp:2d} | {tpr:6.2f} | {fpr:6.2f}")

# 2. Cálculo da AUC pela Regra dos Trapézios
auc = 0.0
for i in range(len(fprs) - 1):
    largura = fprs[i + 1] - fprs[i]
    altura_media = (tprs[i] + tprs[i + 1]) / 2.0
    auc += largura * altura_media

print("-" * 36)
print(f"AUC (Regra dos Trapézios): {auc:.4f} ({auc * 100:.2f}%)")