import streamlit as st
import google.generativeai as genai
from PIL import Image
import os

# Configuració de la pàgina
st.set_page_config(page_title="AI Calorie Counter", page_icon="🍎")

# Configuració de l'API de Google Gemini
os.environ["GOOGLE_API_KEY"] = "AIzaSyBqJScyWf3nyJsPNFmQ8UVKk5b..." # Assegura't que aquí hi hagi la teva clau completa
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

def get_gemini_response(image):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = """
    Ets un expert en nutrició. Analitza la imatge del plat i:
    1. Identifica tots els aliments visibles.
    2. Estima les quantitats (grams/porcions).
    3. Calcula les calories per cada aliment i el total.
    4. Dona un desglossament de macronutrients (Proteïnes, Carbohidrats, Greixos).
    Respon de forma clara i estructurada en català.
    """
    response = model.generate_content([prompt, image])
    return response.text

# Interfície d'usuari
st.title("🍎 AI Calorie Counter (Estil Cal AI)")
st.subheader("Puja una foto del teu plat i l'IA farà la resta")

uploaded_file = st.file_uploader("Tria una imatge...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Plat a analitzar', use_container_width=True)
    
    submit = st.button("Calcular Calories")

    if submit:
        with st.spinner('Analitzant el plat... 🥗'):
            try:
                response = get_gemini_response(image)
                st.success("Anàlisi completat!")
                st.markdown("### Resultats de l'Anàlisi:")
                st.write(response)
            except Exception as e:
                st.error(f"Error: {e}")
