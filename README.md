# PokeChat - AI-Powered Pokémon Assistant

PokeChat is an intelligent chatbot built with **Python** and **Streamlit** that helps you discover everything about Pokémon. It uses **Google Gemini AI** in an agentic workflow to autonomously fetch data from the [PokeAPI](https://pokeapi.co) and provide detailed, natural language answers.

## 🌟 Features

- **Agentic AI**: Powered by Google Gemini, the bot understands complex questions and calls specific tools to get the answer.
- **Rich Data**: Access detailed stats, images, locations, abilities, growth rates, and more.
- **Theme Support**: Choose your vibe with **Default**, **Light Mode**, **Dark Mode**, or the nostalgic **Retro Gameboy** theme.
- **Chat History**: Keeps track of your conversation so you can ask follow-up questions.

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **AI Model**: Google Gemini (via `google-generativeai`)
- **Data Source**: PokeAPI
- **Language**: Python 3.13

## 📋 Prerequisites

- Python 3.13+
- A Google Cloud API Key for Gemini (Get one [here](https://aistudio.google.com/))

## 🚀 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/juniusvariant/pokechat.git
    cd pokechat
    ```

2.  **Set up a Virtual Environment**:
    ```bash
    python3.13 -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🎮 Usage

1.  **Run the Application**:
    ```bash
    streamlit run app.py
    ```

2.  **Configure the Bot**:
    - Open the URL provided in your terminal (usually `http://localhost:8501`).
    - In the **Sidebar**, enter your **Gemini API Key**.
    - (Optional) Select a **Theme** from the dropdown.

3.  **Ask Questions!**
    - *"Where can I catch Pikachu?"*
    - *"What are the stats of Charizard?"*
    - *"Tell me about the ability Static."*
    - *"Does Eevee have different forms?"*

## 🧰 Available Tools

The AI has access to the following data points:
- **Pokemon Data**: Basic stats, types, height, weight.
- **Location Area**: Where to find a Pokemon.
- **Species**: Lore and evolutionary details.
- **Abilities**: Effect of abilities.
- **Growth Rate**: How fast they level up.
- **Habitats**: What terrain they live in.
- **Forms**: Alternate visual forms.
- **Colors**: Pokedex color classification.
- **Gender**: Gender ratios.

## 📄 License

This project is open source. Data provided by [PokeAPI](https://pokeapi.co/).
