<div align="center">

# 🌦️ AI Weather Assistant

### An LLM-powered weather assistant built with Python, Groq, LangChain and the Model Context Protocol (MCP)

<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+">
<img src="https://img.shields.io/badge/MCP-Model_Context_Protocol-7C3AED?style=for-the-badge" alt="MCP">
<img src="https://img.shields.io/badge/LangChain-Integration-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain">
<img src="https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge" alt="Groq">
<img src="https://img.shields.io/badge/uv-Package_Manager-DE5FE9?style=for-the-badge" alt="uv">

<br><br>

## 👨‍💻 Lavi Tarar

**SQL Developer | Aspiring Data Engineer | Exploring AI Engineering**

<a href="https://github.com/lavitarar"><img src="https://img.shields.io/badge/GitHub-lavitarar-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
<a href="https://www.linkedin.com/in/lavi-tarar"><img src="https://img.shields.io/badge/LinkedIn-Lavi_Tarar-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
<a href="mailto:lavitarar134@gmail.com"><img src="https://img.shields.io/badge/Email-Contact_Me-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>

</div>

---

## 📑 Table of Contents

- [About the Project](#-about-the-project)
- [Key Objectives](#-key-objectives)
- [Tech Stack](#️-tech-stack)
- [Architecture](#️-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [MCP Server Development](#-mcp-server-development)
- [Security](#-security)
- [Learning Outcomes](#-learning-outcomes)
- [Roadmap](#-roadmap)
- [About Me](#-about-me)

---

## 📌 About the Project

**AI Weather Assistant** is a Python application that explores how Large Language Models (LLMs) can work with external tools and services through the **Model Context Protocol (MCP)**.

Instead of relying only on an LLM's internal knowledge, the project connects the model to external tools that retrieve relevant information, which is then turned into a conversational answer.

> 🎯 **Goal:** Understand how modern AI assistants and agents communicate with external systems through standardized tool integration.

## ✨ Key Objectives

- 🤖 Build an AI-powered conversational weather assistant
- 🔗 Integrate a Groq LLM using LangChain
- 🔌 Implement MCP-based client-server communication
- 🌐 Explore external tool integration through MCP
- 🐍 Develop practical Python application skills
- 🔐 Manage API keys and environment variables securely

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core application development |
| **Groq API** | LLM inference |
| **LangChain** | LLM application integration |
| **MCP** | Standardized AI-to-tool communication |
| **mcp-use** | MCP client integration |
| **uv** | Dependency and virtual environment management |
| **Node.js & npm** | MCP Inspector support |
| **Git & GitHub** | Version control and hosting |

## 🏗️ Architecture

High-level design of the application:

```mermaid
flowchart TD
    A([👤 User: Weather Query]) --> B[🤖 AI Weather Assistant]
    B --> C[🧠 LangChain + Groq LLM]
    C --> D[🔌 MCP Client]
    D --> E[🛠️ MCP Server: Weather Tools]
    E --> F[🌦️ Weather Information and Tool Results]
    F --> G([💬 AI-Generated Answer])
```

## 📂 Project Structure

```text
AI-Weather-Assistant/
│
├── mcpserver/          # MCP server-related components
├── server/
│   ├── client.py       # MCP client implementation
│   ├── weather.json    # Weather-related data
│   └── weather.py      # Weather MCP server
├── src/                # Application source code
│
├── .env                # Private API credentials (not committed)
├── .env.example        # Environment configuration template
├── .gitignore          # Git exclusion rules
├── main.py             # Application entry point
├── pyproject.toml      # Project dependencies
├── uv.lock             # Dependency lock file
└── README.md           # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or a compatible version
- [uv](https://docs.astral.sh/uv/) package manager
- Node.js and npm
- Git
- A [Groq API key](https://console.groq.com/keys)

### 1. Clone the repository

```bash
git clone https://github.com/lavitarar/AI-Weather-Assistant.git
cd AI-Weather-Assistant
```

### 2. Create and activate a virtual environment

```bash
uv venv
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Then add your key to `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the application

```bash
uv run python main.py
```

## 🔌 MCP Server Development

The weather MCP server is located at `server/weather.py`. To test its capabilities in the MCP Inspector, run:

```bash
uv run mcp dev server/weather.py
```

## 🔐 Security

| File | Purpose | On GitHub |
|---|---|---|
| `.env` | Actual API credentials | ❌ Private |
| `.env.example` | Configuration template | ✅ Public |
| `.gitignore` | Excludes sensitive files | ✅ Public |

- Keep API keys inside `.env` and never hardcode them
- Exclude `.env` from Git tracking
- Rotate credentials immediately if they are exposed

## 📚 Learning Outcomes

Through this project I am building practical knowledge of:

- Python development and project management
- LLMs, Groq API integration and LangChain fundamentals
- MCP architecture and client-server communication
- AI tool integration
- API security and environment variables
- Git and GitHub workflows

## 🔮 Roadmap

- [ ] Add more weather-related MCP tools
- [ ] Improve natural-language weather queries
- [ ] Implement advanced AI agent workflows
- [ ] Add structured logging and error handling
- [ ] Explore multi-tool agent orchestration
- [ ] Build an improved conversational interface
- [ ] Integrate more external data sources

## 🙋 About Me

I'm **Lavi Tarar**, a SQL Developer and aspiring Data Engineer passionate about Data Engineering, Artificial Intelligence and building practical applications.

**Currently exploring:** Data Engineering and SQL • Python and Data Processing • LLMs • LangChain and MCP • AI Agents

📫 **Let's connect:** [GitHub](https://github.com/lavitarar) • [LinkedIn](https://www.linkedin.com/in/lavi-tarar) • [lavitarar134@gmail.com](mailto:lavitarar134@gmail.com)

---

<div align="center">

⭐ **If you find this project useful, please star the repository!**

**Built with ❤️ by Lavi Tarar**

*Exploring the intersection of Data Engineering and Artificial Intelligence*

</div>
