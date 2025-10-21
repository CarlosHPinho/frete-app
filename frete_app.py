# frete_app.py
import streamlit as st

# Dados base
preco_gasolina = 6.55      # R$ por litro
consumo_km_l = 35           # km por litro (Bros 125)
base_fixa = 3.00            # custo mínimo fixo (tempo, serviço, partida)
adicional_km = 1.0          # adicional por km rodado

# Função de cálculo
def calcular_frete(distancia_km):
    custo_combustivel = (distancia_km / consumo_km_l) * preco_gasolina
    valor_total = base_fixa + custo_combustivel + (distancia_km * adicional_km)
    return round(valor_total, 2)

# Layout do app
st.title("🚚 Calculadora de Frete - Honda Bros 125")

st.markdown("""
Digite a distância em km e clique no botão para calcular o valor sugerido do frete.
""")

# Entrada do usuário
distancia = st.number_input("Distância (km):", min_value=0.0, step=0.1)

# Botão de cálculo
if st.button("Calcular Frete"):
    frete = calcular_frete(distancia)
    st.success(f"💰 Valor sugerido para {distancia} km: R$ {frete}")

    