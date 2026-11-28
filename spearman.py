# 1. Importação da função
# Importa o spearmanr
from scipy.stats import spearmanr

# 2. Definição das listas de dados
# 'idhm' guarda os valores do Índice de Desenvolvimento Humano Municipal de 6 localidades (em ordem decrescente).
idhm = [0.862, 0.854, 0.847, 0.538, 0.486, 0.469]

# 'taxa' guarda os valores correspondentes de outra métrica (ex: taxa de algum indicador) para essas mesmas 6 localidades.
# A posição 0 de 'idhm' (0.862) corresponde à posição 0 de 'taxa' (2.00), e assim por diante.
taxa = [2.00, 0.00, 2.23, 4.47, 0.50, 1.81]

# 3. Cálculo da correlação e desempacotamento
# A função spearmanr(idhm, taxa) compara o ranking das duas listas e devolve dois resultados de uma vez.
# O primeiro resultado vai para a variável 'rho' e o segundo vai para a variável 'p'.
rho, p = spearmanr(idhm, taxa)

# 4. Arredondamento e exibição
print(round(rho, 2))  # 0.03