# Multi-Agent Blog Generator

An AI-powered research and blog generation application built using **CrewAI, Groq API, Serper API, and Streamlit**.

The application uses three AI agents to collect information from the internet, analyze research findings, and generate structured blogs automatically.

## Features

- **Internet Data Collection:** Collects relevant information and sources using Serper.
- **Research Analysis:** Analyzes collected information, removes duplicates, and organizes key findings.
- **Blog Generation:** Creates detailed and structured blogs using the research analysis.
- **Interactive UI:** Provides a Streamlit interface for entering topics and viewing generated blogs.
- **Download Blog:** Downloads generated blogs in Markdown format.

## Agent Workflow

1. **Agent 1 – Internet Data Collector**
   - Searches the internet using Serper.
   - Collects relevant sources, titles, URLs, and descriptions.

2. **Agent 2 – Research Analyst**
   - Analyzes collected information.
   - Identifies key findings, topics, benefits, challenges, and research gaps.

3. **Agent 3 – Blog Writer**
   - Converts research analysis into a detailed blog.
   - Organizes content with headings, explanations, and references.

## Technologies Used

- Python
- CrewAI
- Groq API
- Serper API
- Streamlit
- LiteLLM
- Python-dotenv

## Project Structure

```text
multiagentprojectnew/
│
├── agent1.py
├── agent2.py
├── agent3.py
├── main.py
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

```bash
cd multiagentprojectnew
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the project root directory.

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

Get your API keys from:

- Groq: https://console.groq.com/
- Serper: https://serper.dev/

**Note:** Never upload your `.env` file or API keys to GitHub.

### 6. Run the application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## How It Works

1. Enter a research topic in the Streamlit interface.
2. Agent 1 collects relevant internet sources.
3. Agent 2 analyzes and organizes the collected information.
4. Agent 3 generates a detailed blog.
5. Preview and download the generated blog in Markdown format.

## Future Improvements

- Research results preview before blog generation.
- Blog history and management.
- Customizable blog length and writing style.
- Improved agent execution tracking.
- Export blogs to PDF and DOCX.

---

**Developed using Python, CrewAI, Groq, Serper, and Streamlit.**