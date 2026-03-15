# LangChain Multi-Agent AI System

A powerful multi-agent AI system built with LangChain and Streamlit, featuring three specialized AI agents:

- **LLM Chat Agent** - Uses Mistral-7B-Instruct model for text generation (requires HuggingFace token)
- **Weather Agent** - Fetches real-time weather data from Open-Meteo API (FREE - no API key needed)
- **News Agent** - Retrieves news headlines from RSS feeds (FREE - no API key needed)

## 🚀 Features

- **Multi-Agent Architecture** - Three specialized agents working together
- **LangChain Integration** - Uses LangChain for LLM orchestration
- **HuggingFace Hub** - Free LLM access using Mistral-7B-Instruct
- **Real-time Data** - Weather from Open-Meteo, News from RSS feeds
- **Beautiful UI** - Streamlit-powered web interface
- **Cloud Ready** - Deploy easily to Streamlit Cloud

## 📁 Project Structure

```
project_root/
├── agents/                    # Agent modules
│   ├── __init__.py           # Package initialization
│   ├── llm_agent.py          # LLM Chat Agent
│   ├── weather_agent.py      # Weather Agent (Open-Meteo)
│   ├── news_agent.py         # News Agent (RSS)
│   └── agent_manager.py      # Agent coordination
├── .streamlit/
│   └── secrets.toml          # Streamlit Cloud secrets
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── .env                      # Local environment variables
└── README.md                 # This file
```

## 🛠️ Prerequisites

Before you begin, you'll need:

1. **Python 3.9 or higher** - [Download Python](https://www.python.org/downloads/)
2. **HuggingFace Token** - Only needed for LLM Chat (free):
   - Get your token from: [HuggingFace Settings](https://huggingface.co/settings/tokens)

**Note:** Weather and News agents are completely FREE and don't require any API keys!

## 📝 Setup Instructions

### Step 1: Create a Virtual Environment

**On Windows (PowerShell):**
```powershell
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key

Create a `.env` file in the project root:

```bash
# .env file - Only HUGGINGFACE_API_TOKEN is needed for LLM Chat
HUGGINGFACE_API_TOKEN=your_huggingface_token_here
```

#### How to Get Your HuggingFace Token:

1. Go to [HuggingFace Settings](https://huggingface.co/settings/tokens)
2. Create a new token (read permission is sufficient)
3. Copy the token

### Step 4: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## 🎮 Using the Application

### LLM Chat
1. Select "LLM Chat" from the sidebar
2. Enter your prompt in the text area
3. Click "Generate Response"
4. Wait for the AI to generate a response

### Weather
1. Select "Weather" from the sidebar
2. Enter a city name (e.g., "London" or "New York, USA")
3. Click "Get Weather"
4. View the current temperature and conditions

### News
1. Select "News" from the sidebar
2. Use the slider to choose how many headlines (1-10)
3. Click "Get News"
4. Browse the latest headlines

## ☁️ Deploying to Streamlit Cloud

Deploying to Streamlit Cloud is free and straightforward!

### Step 1: Prepare Your Repository

1. Create a GitHub repository
2. Upload all project files (except `venv/` folder)
3. Make sure your `.streamlit/secrets.toml` doesn't contain real API keys

### Step 2: Configure Streamlit Cloud Secrets

1. Go to [Streamlit Cloud](https://streamlit.io/cloud)
2. Connect your GitHub account
3. Create a new app and select your repository
4. In the app settings, navigate to "Secrets"
5. Add your HuggingFace token:

```toml
HUGGINGFACE_API_TOKEN = "your_actual_token_here"
```

### Step 3: Deploy

1. Click "Deploy"
2. Wait for Streamlit to build and deploy your app
3. Get your live URL!

## 🔧 Troubleshooting

### Common Issues:

**"HUGGINGFACE_API_TOKEN not found"**
- Make sure your `.env` file is in the project root
- Verify the token is correct

**Weather/News not working**
- Check your internet connection
- Some RSS feeds might be temporarily unavailable

**"Module not found"**
- Make sure you've activated your virtual environment
- Run `pip install -r requirements.txt` again

## 📋 Requirements

```
streamlit>=1.28.0
langchain>=0.1.0
langchain-community>=0.0.10
langchain-huggingface>=0.0.1
requests>=2.31.0
python-dotenv>=1.0.0
feedparser>=6.0.0
```

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) - For the amazing LLM framework
- [HuggingFace](https://huggingface.co/) - For the Mistral model
- [Streamlit](https://streamlit.io/) - For the beautiful UI framework
- [Open-Meteo](https://open-meteo.com/) - For free weather data
- [RSS Feed Providers](https://) - BBC, CNN, NPR, The Guardian

---

Built with ❤️ using LangChain and Streamlit