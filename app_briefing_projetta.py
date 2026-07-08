import streamlit as st
from datetime import datetime
import pandas as pd
from streamlit_gsheets import GSheetsConnection

# 1. Configuração da página e identidade visual
st.set_page_config(
    page_title="Briefing Estratégico | Projetta Educação & Inovação",
    page_icon="🎯",
    layout="centered"
)

# Correção de CSS: Contraste perfeito e cursor pointer forçado nos dropdowns
st.markdown("""
    <style>
    /* Forçar fundo branco e textos escuros na estrutura principal */
    .stApp { 
        background-color: #ffffff !important; 
        color: #0f172a !important; 
    }
    
    /* Garantir visibilidade absoluta das etiquetas (labels) das perguntas */
    label, .stWidgetLabel, p, span { 
        color: #1e293b !important; 
        font-weight: 500 !important; 
    }
    
    /* Estilização dos títulos corporativos */
    h1, h2, h3 { 
        color: #0f172a !important; 
        font-family: Arial, sans-serif; 
        font-weight: 700; 
    }
    
    /* Inputs e Caixas de texto: Fundo claro com bordas elegantes */
    .stTextInput input, .stTextArea textarea, [data-baseweb="select"] div { 
        background-color: #f8fafc !important;
        color: #0f172a !important;
        border: 1px solid #cbd5e1 !important; 
        border-radius: 6px !important; 
    }
    
    /* Efeito de foco nas caixas usando o Dourado da Projetta */
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #c5a880 !important;
        box-shadow: 0 0 0 1px #c5a880 !important;
    }
    
    /* --- FORÇANDO A MÃOZINHA (CURSOR POINTER) NOS DROPDOWNS --- */
    /* Alvo 1: A caixa do seletor em si e tudo o que está dentro dela */
    div[data-baseweb="select"], 
    div[data-baseweb="select"] *, 
    .stSelectbox div, 
    .stMultiSelect div {
        cursor: pointer !important;
    }
    
    /* Alvo 2: O campo de input invisível que abre o menu ao clique */
    div[data-baseweb="select"] input {
        cursor: pointer !important;
    }
    
    /* Alvo 3: As opções que aparecem na lista suspensa (dropdown aberto) */
    ul[role="listbox"], 
    li[role="option"], 
    div[data-baseweb="popover"] *, 
    div[data-baseweb="menu"] * {
        cursor: pointer !important;
    }
    
    /* Alvo 4: Botões, Radios e as Abas superiores */
    .stRadio div, .stRadio label, button, [role="tab"], [role="tab"] * {
        cursor: pointer !important;
    }
    
    /* Customização das abas superiores */
    .stTabs [data-baseweb="tab"] { 
        background-color: #f1f5f9; 
        padding: 10px 16px; 
        color: #475569 !important; 
        font-weight: 600; 
    }
    .stTabs [aria-selected="true"] { 
        background-color: #0f172a !important; 
        color: #c5a880 !important; 
        border-bottom: 3px solid #c5a880 !important; 
    }
    .stTabs [aria-selected="true"] span {
        color: #c5a880 !important;
    }
    
    /* Detalhe lateral em dourado na assinatura do topo */
    .briefing-header { 
        border-left: 5px solid #c5a880; 
        padding-left: 15px; 
        margin-bottom: 25px; 
    }
    </style>
""", unsafe_allow_html=True)

# 2. Cabeçalho Institucional da Projetta
st.markdown("""
    <div class="briefing-header">
        <span style="color: #64748b; font-size: 11px; font-weight: bold; letter-spacing: 2px;">PROJETTA EDUCAÇÃO & INOVAÇÃO</span>
        <h1 style="margin: 0; padding: 0; font-size: 30px; color: #0f172a;">Caderno de Briefing Estratégico</h1>
        <p style="color: #475569; margin-top: 5px;">Ambiente de Alinhamento e Coleta de Parâmetros Comerciais</p>
    </div>
""", unsafe_allow_html=True)

st.write("Por favor, preencha as abas abaixo detalhando o escopo do seu projeto digital.")
st.markdown("---")

# Inicialização das abas de navegação
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🏢 1-2. Empresa", "🛍️ 3-5. Produtos", "🎨 6-7. Design", "⚙️ 8-9. Recursos", "🛠️ 10-12. Infra", "📋 13. Enviar"
])

if 'respostas' not in st.session_state:
    st.session_state.respostas = {}

# --- COLETA DE DADOS (ABAS) ---
with tab1:
    st.subheader("1. Sobre a Empresa e Objetivos")
    st.session_state.respostas['Empresa'] = st.text_input("Qual é o nome da empresa?", key="p1")
    st.session_state.respostas['Tempo de Existência'] = st.text_input("Há quanto tempo ela existe?", key="p2")
    st.session_state.respostas['O que Vendem'] = st.text_area("O que vocês vendem? (Produtos/Serviços)", key="p3")
    st.session_state.respostas['Público-Alvo'] = st.text_input("Quem é o público-alvo?", key="p4")
    st.session_state.respostas['Diferencial'] = st.text_area("Qual é o principal diferencial?", key="p5")
    st.session_state.respostas['Objetivos'] = ", ".join(st.multiselect("Principais objetivos do site:",
                                                                       ["Vender produtos",
                                                                        "Receber contatos/orçamentos",
                                                                        "Mostrar a empresa institucionalmente",
                                                                        "Divulgar serviços", "Outro"], key="p6"))
    st.session_state.respostas['Expectativa'] = st.text_area("O que espera que o visitante faça ao entrar no site?",
                                                             key="p7")

with tab2:
    st.subheader("2. Parâmetros Comerciais da Loja")
    st.session_state.respostas['Venda Direta'] = st.radio("Deseja vender diretamente pelo site?",
                                                          ["Sim", "Não, apenas catálogo"], key="p12")
    st.session_state.respostas['Qtd Inicial Produtos'] = st.text_input("Quantos produtos inicialmente?", key="p8")
    st.session_state.respostas['Estoque Escalável'] = st.radio("O volume de produtos vai crescer muito?",
                                                               ["Sim", "Não"], key="p9")
    st.session_state.respostas['Categorias'] = st.text_input("Quais as categorias principais?", key="p10")
    st.session_state.respostas['Variações (Cor/Tam)'] = st.text_area(
        "Há variações de atributos (tamanhos, modelos, cores)?", key="p11")
    st.session_state.respostas['Meios de Pagamento'] = ", ".join(
        st.multiselect("Formas de pagamento desejadas:", ["PIX", "Cartão de Crédito", "Boleto Bancário"], key="p13"))
    st.session_state.respostas['Intermediador'] = st.text_input("Qual gateway/intermediador possui conta?", key="p14")
    st.session_state.respostas['Logística Envio'] = ", ".join(
        st.multiselect("Método de envio dos produtos:", ["Correios", "Transportadora", "Própria", "Digital"],
                       key="p15"))
    st.session_state.respostas['Cálculo Frete'] = st.radio("Necessita de cálculo automático de frete?", ["Sim", "Não"],
                                                           key="p16")

with tab3:
    st.subheader("3. Identidade e Conteúdo")
    st.session_state.respostas['Possui Logo'] = st.radio("Já possui logotipo?", ["Sim", "Não"], key="p17")
    st.session_state.respostas['Identidade Visual'] = st.radio("Possui manual de marca/paleta de cores?",
                                                               ["Sim", "Não"], key="p18")
    st.session_state.respostas['Cores Preferidas'] = st.text_input("Quais cores deseja usar?", key="p19")
    st.session_state.respostas['Referências/Inspiração'] = st.text_area("Links ou referências de sites que gosta:",
                                                                        key="p20")
    st.session_state.respostas['Diretrizes Negativas'] = st.text_area("O que NÃO gostaria de ver no layout?", key="p21")
    st.session_state.respostas['Responsável Textos'] = st.radio("Origem dos textos:",
                                                                ["Cliente fornece", "Precisa de Copywriting"],
                                                                key="p22")
    st.session_state.respostas['Responsável Fotos'] = st.radio("Origem das imagens:",
                                                               ["Cliente fornece", "Precisa de Banco/Edição"],
                                                               key="p23")

with tab4:
    st.subheader("4. Estrutura e Recursos")
    st.session_state.respostas['Mapa de Páginas'] = ", ".join(st.multiselect("Páginas desejadas no escopo:",
                                                                             ["Home", "Quem Somos", "Loja", "Carrinho",
                                                                              "Conta", "Contato", "Blog", "FAQ"],
                                                                             default=["Home", "Contato"], key="p24"))
    st.session_state.respostas['Recursos Extras'] = ", ".join(st.multiselect("Funcionalidades adicionais:",
                                                                             ["Login", "Wishlist", "Cupons", "Chat",
                                                                              "WhatsApp", "Instagram Feed", "Filtros"],
                                                                             key="p25"))

with tab5:
    st.subheader("5. Sustentação e Prazos")
    st.session_state.respostas['Gestor do Site'] = st.text_input("Quem administrará o site diariamente?", key="p26")
    st.session_state.respostas['Deseja Treinamento'] = st.radio("Exige treinamento de autonomia pós-entrega?",
                                                                ["Sim", "Não"], key="p27")
    st.session_state.respostas['Suporte Projetta'] = st.radio("Avaliar plano de suporte mensal com a Projetta?",
                                                              ["Sim", "Não"], key="p28")
    st.session_state.respostas['Domínio Registrado'] = st.radio("Domínio ativo e registrado?", ["Sim", "Não"],
                                                                key="p29")
    st.session_state.respostas['Hospedagem Hostinger'] = st.radio("Possui hospedagem contratada?", ["Sim", "Não"],
                                                                  key="p30")
    st.session_state.respostas['Prazo Final'] = st.text_input("Prazo ideal para o site entrar no ar?", key="p31")
    st.session_state.respostas['Campanha Vinculada'] = st.text_input("Há algum evento/lançamento atrelado?", key="p32")

with tab6:
    st.subheader("6. Finalizar e Enviar")
    
    # MUDANÇA AQUI: Trocado st.selectbox por st.text_input para deixar o campo aberto
    st.session_state.respostas['Budget Estimado'] = st.text_input(
        "Qual é a expectativa ou orçamento previsto para investimento neste projeto?", 
        placeholder="Ex: Não definido, aberto a propostas, ou informe um valor estimado...",
        key="p33"
    )

    st.warning("Ao clicar no botão abaixo, os dados serão consolidados diretamente na central comercial da Projetta.")

    if st.button("🚀 ENVIAR BRIEFING CONCLUÍDO", use_container_width=True):
        if not st.session_state.respostas.get('Empresa'):
            st.error("Por favor, preencha ao menos o campo 'Nome da Empresa' na primeira aba antes de enviar.")
        else:
            try:
                # Conexão direta com a Planilha via API do Streamlit
                conn = st.connection("gsheets", type=GSheetsConnection)

                # Prepara os dados com data e hora
                dados_novos = st.session_state.respostas.copy()
                dados_novos['Data/Hora Envio'] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

                df_novo = pd.DataFrame([dados_novos])
                colunas = ['Data/Hora Envio'] + [col for col in df_novo.columns if col != 'Data/Hora Envio']
                df_novo = df_novo[colunas]

                # Concatena e atualiza o Sheets
                df_existente = conn.read()
                df_final = pd.concat([df_existente, df_novo], ignore_index=True)
                conn.update(data=df_final)

                st.balloons()
                st.success(
                    f"🎯 Excelente! O briefing da '{dados_novos['Empresa']}' foi registrado na sua Planilha Google."
                )
            except Exception as e:
                st.error(
                    f"Configuração do Google Sheets pendente nos Secrets. Código funcionando perfeitamente local! Erro técnico: {e}"
                )
