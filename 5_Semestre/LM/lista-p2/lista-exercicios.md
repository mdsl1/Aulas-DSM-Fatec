# Lista Prática de Exercícios de Aprendizado de Máquina

## Módulo 1

1.1) 2. Ele teria uma acurácia de 0,9500 (95%), o que seria uma métrica totalmente enganosa. Como essa baseline chuta sempre a classe majoritária (saudável), ela erra todos os doentes (Recall de 0%), o que para esse cenário é inaceitável. A equipe médica deve priorizar o Recall, acompanhado do F1-Score ou da Precisão como controle secundário. Para esse contexto específico, é muito melhor fazer um exame complementar em alguém saudável (Falso Positivo) do que mandar um paciente doente para casa sem tratamento (Falso Negativo).

## Módulo 2

2.1) 2. Cálculo da Área sob a Curva (AUC) pela Regra dos Trapézios:
- Quando FPR foi de 0,00 para 0,25, TPR = 0,50: Área = 0,25 * 0,50 = 0,125
- Quando FPR foi de 0,25 para 0,50, TPR = 1,00: Área = 0,25 * 1,00 = 0,250
- Quando FPR foi de 0,50 para 0,75, TPR = 1,00: Área = 0,25 * 1,00 = 0,250
- Quando FPR foi de 0,75 para 1,00, TPR = 1,00: Área = 0,25 * 1,00 = 0,250
Somando as fatias: 0,125 + 0,250 + 0,250 + 0,250 = 0,875.

Interpretação probabilística: Um AUC = 0,875 significa que, se sortearmos aleatoriamente um par composto por uma instância positiva real e uma negativa real, há 87,5% de probabilidade de o classificador ter atribuído um score de probabilidade maior para a instância positiva do que para a negativa.

## Módulo 3

3.1) 3. Se a renda (x2) fosse informada em Reais brutos (ex.: 6.000 em vez de 6), a diferença quadrática dessa variável na fórmula da distância Euclidiana ficaria na ordem dos milhões, enquanto a diferença do tempo de emprego (x1) continuaria na ordem das unidades. Como consequência, a renda dominaria completamente o cálculo da distância, tornando o atributo tempo de emprego irrelevante na escolha dos vizinhos.
Para evitar esse problema, é indispensável aplicar uma etapa de pré-processamento de escala antes do k-NN, como a Normalização (Min-Max Scaling, reajustando os atributos para [0, 1]) ou a Padronização (Z-Score / StandardScaler, com média 0 e desvio padrão 1).

## Módulo 4

4.1) 2. Pelo critério guloso do algoritmo ID3, o atributo que deve ocupar a raiz da árvore é "Histórico de Crédito", pois apresentou o maior Ganho de Informação (0,1750 bits) em comparação com "Garantia de Imóvel" (0,0271 bits).

4.2) Com a substituição do nó interno N7 por uma folha com a classe majoritária local, os erros na validação caem de 12 para 9 erros (12 - 4 + 1 = 9), elevando a acurácia de validação de 80,0% para 85,0%.
Decisão técnica: O algoritmo de poda por redução de erro (Reduced-Error Pruning) deve efetivar a poda do nó N7, pois a remoção da subárvore simplifica o modelo, reduz o overfitting e melhora o desempenho no conjunto de validação.

## Módulo 5

5.1) 2. Se a gerência escolhesse o modelo apenas pelo maior Recall (TPR), seria escolhido o Modelo B (95% contra 80% do Modelo A).
Entretanto, diante dos custos financeiros reais, o modelo que deve ser colocado em produção é o Modelo A (Árvore de Decisão Podada), com custo total de R$ 13.960,00 frente aos R$ 18.340,00 do Modelo B. Embora o Modelo B reduza o custo de fraudes não detectadas (FN), seu aumento na taxa de falsos positivos (de 2% para 8% sobre 9.900 transações legítimas) gera 792 bloqueios indevidos (R$ 15.840,00), superando o ganho obtido. A escolha do Modelo A economiza R$ 4.380,00 a cada lote de 10.000 transações.