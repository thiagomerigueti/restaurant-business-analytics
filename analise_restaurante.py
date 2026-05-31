import pandas as pd

# Usando uma URL oficial e pública que nunca cai
# Explicação dos dados: https://rdrr.io/cran/reshape2/man/tips.html
url_correta = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df_restaurante = pd.read_csv(url_correta)

# Olhando as primeiras linhas para entender a nova tabela
print("--- NOVA BASE DE DADOS CARREGADA ---")
print(df_restaurante.head())
print("---------------------")
print(df_restaurante.info())
print("---------------------")
print(df_restaurante.describe())
print("---------------------")
print(df_restaurante.tail())

'''
Format
A data frame with 244 rows and 7 variables

Details
tip in dollars,
bill in dollars,
sex of the bill payer,
whether there were smokers in the party,
day of the week,
time of day,
size of the party.
'''

# Vamos agrupar por DIA e somar o TOTAL DA CONTA
faturamento_por_dia = df_restaurante.groupby('day')['total_bill'].sum().sort_values(ascending=False)
print(faturamento_por_dia)
print("---------------------")
# Vamos agrupar por DIA e somar o TOTAL DA GORJETA
gorjeta_por_dia = df_restaurante.groupby('day')['tip'].sum().sort_values(ascending=False)
print(gorjeta_por_dia)
print("---------------------")

print("--- 1. GORJETAS (tip) POR DIA ---")
gorjeta_por_dia = df_restaurante.groupby('day')['tip'].sum().sort_values(ascending=False)
print(gorjeta_por_dia)

print("\n--- 2. QUEM DÁ MAIS GORJETA: HOMEM (Male) OU MULHER (Female)? ---")
gorjeta_por_sexo = df_restaurante.groupby('sex')['tip'].sum()
print(gorjeta_por_sexo)

print("\n--- 3. COMBINAÇÃO: SEXO E FUMANTE ---")
gorjeta_sexo_fumante = df_restaurante.groupby(['sex', 'smoker'])['tip'].sum().sort_values(ascending=False)
print(gorjeta_sexo_fumante)

print("\n--- 4. GORJETAS POR TAMANHO DA MESA (size) ---")
gorjeta_por_tamanho = df_restaurante.groupby('size')['tip'].mean()
print(gorjeta_por_tamanho)

print("\n--- 5. FATURAMENTO POR TURNO (time: Dinner ou Lunch) ---")
faturamento_turno = df_restaurante.groupby('time')['total_bill'].sum()
print(faturamento_turno)

print("--- 1. TAMANHO MÉDIO DA MESA: ALMOÇO (Lunch) OU JANTA (Dinner)? ---")
mesa_por_turno = df_restaurante.groupby('time')['size'].mean()
print(mesa_por_turno)

print("\n--- 2. QUEM PAGA AS MESAS MAIORES: HOMENS OU MULHERES? (Média do tamanho da mesa) ---")
mesa_por_sexo = df_restaurante.groupby('sex')['size'].mean()
print(mesa_por_sexo)

print("\n--- 3. QUANTIDADE DE MOVIMENTO (Almoço vs Janta) POR DIA DA SEMANA ---")
movimento_dia_turno = df_restaurante.groupby(['day', 'time']).size().unstack().fillna(0)
print(movimento_dia_turno)

print("--- 1. VALOR TOTAL DE GORJETAS POR TURNO (Lunch vs Dinner) ---")
gorjetas_por_turno = df_restaurante.groupby('time')['tip'].sum().sort_values(ascending=False)
print(gorjetas_por_turno)

print("\n--- 2. FATURAMENTO DA SEXTA-FEIRA (Friday) POR TURNO ---")
df_sexta = df_restaurante[df_restaurante['day'] == 'Fri']
faturamento_sexta_turno = df_sexta.groupby('time')['total_bill'].sum()
print(faturamento_sexta_turno)

print("\n--- 3. DETALHE DA QUINTA-FEIRA (Thursday): ALMOÇO VS JANTAR ---")
df_quinta = df_restaurante[df_restaurante['day'] == 'Thur']
faturamento_quinta_turno = df_quinta.groupby('time')['total_bill'].sum()
print(faturamento_quinta_turno)

print("--- ANÁLISE COMPLETA: NÚMERO DE MESAS ATENDIDAS POR DIA E TURNO ---")
tabela_atendimentos = df_restaurante.groupby(['day', 'time']).size().unstack().fillna(0)
print(tabela_atendimentos)