import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(
    page_title="Alcyan App",
    page_icon="🚀",
    layout="wide"
)

def main():
    st.title("🚀 Alcyan Application")
    st.write("Aplicación web segura y escalable")
    
    # Test backend connection
    try:
        response = requests.get(f"{BACKEND_URL}/health")
        if response.status_code == 200:
            st.success("✅ Conexión con backend exitosa")
        else:
            st.error("❌ Error de conexión con backend")
    except Exception as e:
        st.error(f"❌ No se puede conectar al backend: {e}")

if __name__ == "__main__":
    main()