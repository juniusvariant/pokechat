import streamlit as st
import google.generativeai as genai
from utils import (
    get_pokemon_data,
    get_pokemon_location_area,
    get_pokemon_color,
    get_pokemon_forms,
    get_pokemon_habitats,
    get_pokemon_species,
    get_pokemon_ability,
    get_pokemon_growth_rate,
    get_pokemon_gender
)

# Set page configuration
st.set_page_config(
    page_title="Welcome to PokeChat!",
    page_icon="🐛",
    layout="centered"
)

# Initialize Chat History for UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize Gemini History for context persistence
if "gemini_history" not in st.session_state:
    st.session_state.gemini_history = []

# Sidebar
with st.sidebar:
    st.header("Settings")
    gemini_api_key = st.text_input("Gemini API Key", type="password", placeholder="Enter Google API Key")
    
    # Theme Selector
    theme = st.selectbox("Choose Theme", ["Default", "Light Mode", "Dark Mode", "Retro Gameboy"])

    if st.button("Clear History"):
        st.session_state.messages = []
        st.session_state.gemini_history = []
        st.experimental_rerun()
        
    st.markdown("---")
    st.markdown("**Available Tools:**")
    st.caption("- Get Data\n- Get Location\n- Get Color\n- Get Forms\n- Get Habitats\n- Get Species\n- Get Ability\n- Get Growth Rate\n- Get Gender")

# CSS Generator based on Theme
def get_custom_css(theme_name):
    # Base CSS
    css = """
    <style>
        .main-title {
            text-align: center;
            font-family: 'Arial', sans-serif;
            font-size: 3rem;
            margin-bottom: 2rem;
        }
        .type-badge {
            display: inline-block;
            padding: 0.25em 0.75em;
            margin: 0.25em;
            border-radius: 1rem;
            color: white;
            font-size: 0.8em;
        }
    """
    
    if theme_name == "Default":
        css += """
        .main-title {
            color: #ffcb05;
            text-shadow: 2px 2px #3c5aa6;
        }
        .pokemon-card {
            background-color: #f0f2f6;
            border: 1px solid #e0e0e0;
            color: black;
        }
        .gemini-text {
            background-color: #e8f0fe;
            color: #1f1f1f;
            padding: 1rem;
            border-radius: 10px;
            margin-top: 1rem;
            border-left: 5px solid #4285f4;
        }
        .type-badge {
            background-color: #3c5aa6;
        }
        """
    elif theme_name == "Light Mode":
        css += """
        .main-title {
            color: #333;
            text-shadow: 1px 1px #eee;
        }
        .pokemon-card {
            background-color: #ffffff;
            border: 1px solid #ddd;
            color: #333;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .gemini-text {
            background-color: #f8f9fa;
            color: #333;
            padding: 1rem;
            border-radius: 10px;
            margin-top: 1rem;
            border-left: 5px solid #bbb;
        }
        .type-badge {
            background-color: #777;
        }
        """
    elif theme_name == "Dark Mode":
        css += """
        .main-title {
            color: #ffcb05;
            text-shadow: 2px 2px #3c5aa6;
        }
        .pokemon-card {
            background-color: #262730;
            border: 1px solid #444;
            color: white;
        }
        .gemini-text {
            background-color: #383a47;
            color: white;
            padding: 1rem;
            border-radius: 10px;
            margin-top: 1rem;
            border-left: 5px solid #ffcb05;
        }
        .type-badge {
            background-color: #555;
        }
        /* Override Streamlit Metrics for Dark Mode visibility if needed */
        [data-testid="stMetricValue"] {
            color: white !important;
        }
        """
    elif theme_name == "Retro Gameboy":
        css += """
        @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');
        
        .main-title {
            font-family: 'Press Start 2P', cursive;
            color: #8bac0f;
            text-shadow: 2px 2px #0f380f;
            font-size: 2rem;
        }
        .stApp {
            background-color: #9bbc0f;
        }
        .pokemon-card {
            background-color: #8bac0f;
            border: 4px solid #0f380f;
            color: #0f380f;
            font-family: 'Press Start 2P', cursive;
            font-size: 0.8rem;
            box-shadow: 5px 5px 0px #0f380f;
        }
        .gemini-text {
            background-color: #8bac0f;
            color: #0f380f;
            border: 4px solid #0f380f;
            padding: 1rem;
            font-family: 'Press Start 2P', cursive;
            font-size: 0.7rem;
            margin-top: 1rem;
        }
        .type-badge {
            background-color: #0f380f;
            color: #9bbc0f;
            border-radius: 0;
        }
        /* Force font on all text in main container */
        .block-container {
            font-family: 'Press Start 2P', cursive;
            color: #0f380f;
        }
        """
    
    css += "</style>"
    return css

# Inject CSS
st.markdown(get_custom_css(theme), unsafe_allow_html=True)

st.markdown('<h1 class="main-title">Welcome to PokeChat!</h1>', unsafe_allow_html=True)

# ------------------------------------------------------------------
# LOGIC
# ------------------------------------------------------------------

# 1. Define Tools
tools_list = [
    get_pokemon_data,
    get_pokemon_location_area,
    get_pokemon_color,
    get_pokemon_forms,
    get_pokemon_habitats,
    get_pokemon_species,
    get_pokemon_ability,
    get_pokemon_growth_rate,
    get_pokemon_gender
]

# 2. Display History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Chat Input
if prompt := st.chat_input("Ask me about Pokémon! (e.g. 'Where can I catch Pikachu?')"):
    # Add to UI history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate Response
    with st.chat_message("assistant"):
        if not gemini_api_key:
            st.warning("Please enter a Gemini API Key in the sidebar to use the Agent capabilities.")
        else:
            try:
                # Configure API
                genai.configure(api_key=gemini_api_key)
                
                # Initialize Model with Tools
                # Keeping user's preference for 'gemini-2.5-flash' (assuming it works or was a typo intention)
                model = genai.GenerativeModel(
                    model_name='gemini-2.5-flash', 
                    tools=tools_list,
                    system_instruction="You are a helpful Pokemon Professor that can use multiple languages such as English, Japanese, Korean, and Indonesian. Use the provided tools to answer user questions accurately. You can call multiple tools to gather information. Always answer the question with descriptive text. Format your answers nicely in Markdown. Always offer follow-up questions nicely in Markdown. Use tables for stats and give image of the pokemon if possible."
                )
                
                # Start Chat with History
                chat = model.start_chat(
                    history=st.session_state.gemini_history,
                    enable_automatic_function_calling=True
                )
                
                with st.spinner("Professor is thinking..."):
                    # Send message
                    response = chat.send_message(prompt)
                    
                    # Update History
                    st.session_state.gemini_history = chat.history
                    
                    # Display Answer with extra wrapper div depending on theme?
                    # Streamlit handles markdown well, but we wrap it in a div if we want specific background
                    # For now just pure markdown + global CSS is safer
                    st.markdown(response.text)
                    
                    # Add to UI history
                    st.session_state.messages.append({"role": "assistant", "content": response.text})
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
