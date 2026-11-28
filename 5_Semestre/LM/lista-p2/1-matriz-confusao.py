TN=920
FP=30
FN=10
TP=40
total = TN + FP + FN + TP

acuracia_global = (TP + TN) / total
recall = TP / (TP + FN)
especificidade = TN  / (TN + FP)
precisao = TP / (TP + FP)
f1_score = 2 * (precisao * recall) / (precisao + recall)

acuracia_modelo_ingenuo = (TN + FP) / total

print(f"\nAcurácia Global: {acuracia_global:4f}")
print(f"Recall (TPR): {recall:.4f}")
print(f"Especificidade: {especificidade:.4f}")
print(f"Precisão: {precisao:.4f}")
print(f"F1-Score: {f1_score:.4f}")
print(f"\nAcuracia do modelo ingenuo: {acuracia_modelo_ingenuo:.4f}")