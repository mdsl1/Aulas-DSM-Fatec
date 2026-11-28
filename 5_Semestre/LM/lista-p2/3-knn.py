"""
Módulo 3 - Exercício 3.1: Algoritmo k-NN (Votação Simples e Ponderada)
"""
import numpy as np

# Base de treinamento: [Tempo de Emprego (x1), Renda em R$ mil (x2)]
nomes = ["A", "B", "C", "D", "E"]
X_treino = np.array([
    [2, 4],
    [3, 6],
    [5, 8],
    [6, 8],
    [1, 3],
], dtype=float)
y_treino = np.array([1, 0, 0, 0, 1])

# Novo solicitante
xq = np.array([3.0, 6.0])

# 1. Distâncias Euclidianas e Votação Majoritária Simples (k = 3)
distancias = np.sqrt(np.sum((X_treino - xq) ** 2, axis=1))

print("\nDistâncias Euclidianas até xq = (3, 6):")
for nome, d, classe in zip(nomes, distancias, y_treino):
    print(f"  Exemplo {nome}: d = {d:.4f} | Classe real (y) = {classe}")

k = 3
idx_k = np.argsort(distancias)[:k]

print(f"\n{k} vizinhos mais próximos:")
for i in idx_k:
    print(f"  {nomes[i]} -> d = {distancias[i]:.4f}, classe = {y_treino[i]}")

valores, contagens = np.unique(y_treino[idx_k], return_counts=True)
pred_simples = int(valores[np.argmax(contagens)])
print(f"\nClasse predita (Votação Simples): {pred_simples}")

# 2. Votação Ponderada pelo inverso do quadrado da distância (w_i = 1 / d^2)
eps = 1e-9  # Evita divisão por zero quando d == 0 (exemplo B idêntico a xq)
pesos = 1.0 / (distancias[idx_k] ** 2 + eps)

peso_classe_0 = float(np.sum(pesos[y_treino[idx_k] == 0]))
peso_classe_1 = float(np.sum(pesos[y_treino[idx_k] == 1]))
pred_ponderada = 0 if peso_classe_0 > peso_classe_1 else 1

print(f"\nPeso Classe 0: {peso_classe_0:.4e} | Peso Classe 1: {peso_classe_1:.4f}")
print(f"Classe predita (Votação Ponderada): {pred_ponderada}")
print(f"O resultado predito se altera? {'Sim' if pred_ponderada != pred_simples else 'Não'}")