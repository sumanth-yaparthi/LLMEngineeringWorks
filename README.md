# LLMEngineeringWorks

A personal repository containing hands-on LLM Engineering exercises, experiments, implementations, and independent projects.

## Technologies

- Python
- OpenRouter
- Google Gemini
- Ollama
- Large Language Models (LLMs)
- Prompt Engineering
- Embeddings
- Retrieval-Augmented Generation (RAG)
- AI Agents

## Project Objectives

- Implement practical LLM Engineering concepts.
- Experiment with different LLM providers and models.
- Build standalone Python applications.
- Explore local and cloud-based LLM integrations.
- Maintain reusable implementations and learning resources.

## Development Environment

- IDE: Visual Studio Code
- Language: Python
- Environment: Python Virtual Environment
- Version Control: Git

## Setup

Clone the repository and create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure API keys in your local `.env` file using `.env.example` as a reference.

## Repository Structure

Projects and exercises are organized independently based on their topics and requirements.


## Running the Streamlit Application

Follow these steps to run the Streamlit application locally.

1. Open PowerShell or the VS Code terminal.
2. Navigate to the project root directory:

   ```powershell
   cd C:\Users\****\****\LLMEngineeringWorks
   ```

3. Activate the virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the required dependencies (if not already installed):

   ```powershell
   pip install -r requirements.txt
   ```

5. Make sure your `.env` file is configured with the required API keys.

6. Start the Streamlit application:

   ```powershell
   python -m streamlit run First/app.py
   ```

7. Streamlit will open the application in your default browser. If it doesn't, open the local URL displayed in the terminal (usually `http://localhost:8501`).

To stop the application, press `Ctrl + C` in the terminal.
