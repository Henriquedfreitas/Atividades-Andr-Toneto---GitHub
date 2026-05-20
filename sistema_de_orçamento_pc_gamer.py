import streamlit as st


st.set_page_config(page_title="Orçador de PC Master Race", page_icon="💻", layout="wide")

st.title("💻 Gerador de Orçamento para Montagem de PC")
st.markdown("Selecione as peças abaixo para calcular o valor total do seu setup.")


componentes = {
    "Processador (CPU)": {
        "Selecione...": 0,
        "Intel Core i5-13400F": 1200,
        "Intel Core i7-14700K": 2600,
        "AMD Ryzen 5 5600X": 950,
        "AMD Ryzen 7 7800X3D": 2800,
    },
    "Placa-Mãe": {
        "Selecione...": 0,
        "Asus Prime B550M-A (AMD)": 700,
        "MSI MAG B760 Tomahawk (Intel)": 1400,
        "ASRock X670E Steel Legend (AMD)": 2300,
    },
    "Memória RAM": {
        "Selecione...": 0,
        "8GB DDR4 3200MHz (1x8GB)": 180,
        "16GB DDR4 3200MHz (2x8GB)": 350,
        "32GB DDR5 6000MHz (2x16GB)": 900,
    },
    "Placa de Vídeo (GPU)": {
        "Selecione...": 0,
        "NVIDIA RTX 4060 8GB": 2100,
        "NVIDIA RTX 4070 Super 12GB": 4500,
        "AMD Radeon RX 7600 8GB": 1800,
        "AMD Radeon RX 7800 XT 16GB": 3900,
    },
    "Armazenamento (SSD/HDD)": {
        "Selecione...": 0,
        "SSD 1TB Kingston NV2 NVMe M.2": 380,
        "SSD 2TB Crucial P3 Plus NVMe": 750,
    },
    "Fonte de Alimentação": {
        "Selecione...": 0,
        "Corsair CV550 550W 80 Plus Bronze": 320,
        "XPG Core Reactor 850W 80 Plus Gold": 650,
    },
    "Gabinete": {
        "Selecione...": 0,
        "Gabinete Gamer Pichau Apus (Preto)": 220,
        "Lian Li O11 Dynamic EVO (Branco)": 1100,
    },
    "Cooler (Air/Water)": {
        "Selecione...": 0,
        "DeepCool AK400 (Air)": 150,
        "Water Cooler Corsair H100x 240mm": 550,
    }
}


col1, col2 = st.columns(2)

selecoes = {}
total_pecas = 0

with col1:
    st.subheader("🛠️ Escolha os Componentes")
 
    for item, opcoes in componentes.items():
        escolha = st.selectbox(f"{item}", list(opcoes.keys()))
        preco = opcoes[escolha]
        selecoes[item] = {"nome": escolha, "preco": preco}
        total_pecas += preco

with col2:
    st.subheader("📊 Resumo do Orçamento")
    
   
    for item, dados in selecoes.items():
        if dados["nome"] != "Selecione...":
            st.write(f"**{item}:** {dados['nome']} - `R$ {dados['preco']:.2f}`")
            
    st.divider()
    
    
    taxa_montagem = st.number_input("Taxa de Montagem / Serviço (R$)", min_value=0, value=150, step=50)
    cupom_desconto = st.text_input("Cupom de Desconto")
    
  
    total_geral = total_pecas + taxa_montagem
    if cupom_desconto.upper() == "GAMER10":
        desconto = total_geral * 0.10
        total_geral -= desconto
        st.success(f"Cupom aplicado! 10% de desconto (-R$ {desconto:.2f})")
    
   
    st.metric(label="VALOR TOTAL DO ORÇAMENTO", value=f"R$ {total_geral:.2f}")

    
    if st.button("Finalizar Orçamento", type="primary"):
        if total_pecas == 0:
            st.error("Por favor, selecione pelo menos uma peça antes de finalizar.")
        else:
            st.balloons()
            st.success("Orçamento gerado com sucesso! Prontinho para enviar ao cliente.")
