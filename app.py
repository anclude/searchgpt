
import streamlit as st

st.set_page_config(
    page_title="SearchGPT",
    page_icon="",
    layout="wide"
)

# Переключение темы
if "theme" not in st.session_state:
    st.session_state.theme = "light"

st.session_state.theme = st.sidebar.selectbox(
    "Тема оформления",
    ["Светлая", "Тёмная"],
    index=0 if st.session_state.theme == "light" else 1
)

if st.session_state.theme == "Тёмная":
    st.markdown("""
        <style>
        .stApp {
            background-color: #111827;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)

st.title("SearchGPT")
st.caption("Интеллектуальная платформа для поиска, исследований и анализа")

st.divider()

st.subheader("Единое рабочее пространство")

section = st.tabs([
    "Поиск",
    "Документы",
    "Исследования",
    "Fact Checker",
    "Visual Lab"
])

with section[0]:
    st.subheader("Интеллектуальный поиск")
    query = st.text_input("Что вы хотите найти?")
    st.info("Модуль интернет-поиска подключим на следующем этапе.")

with section[1]:
    st.subheader("Мои документы")
    st.file_uploader(
        "Загрузить документы",
        type=["pdf", "docx", "txt", "csv", "xlsx"],
        accept_multiple_files=True
    )

with section[2]:
    st.subheader("Deep Research")
    st.write("Глубокие исследования и подготовка аналитических отчётов.")

with section[3]:
    st.subheader("Fact Checker")
    st.write("Проверка утверждений по надёжным источникам.")

with section[4]:
    st.subheader("Visual Lab")
    st.write("Интерактивные схемы, карты связей, графики и визуализации.")
  
