# Criando Assistente de Planejamento Para Engenheiro de Dados
import os
#Streamlit para interface web interativa
import streamlit as st

#Import da classe Groq que se comunica com a API da IA Groq
from groq import Groq

#Configurar a home do streamlit - titulo, icone, layout e estado inicial no menu laterar (sidebar)
st.set_page_config(
  page_title="DE Assistent",
  page_icon="🤖",
  layout="wide",
  initial_sidebar_state="expanded"
)