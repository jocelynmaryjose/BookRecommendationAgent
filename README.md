# Book Recommendation Agent - LangChain Single Agent Project

A beginner-friendly project that teaches you how to build a **single agent** using **LangChain + OpenAI**. This agent collects a user's reading preferences, analyzes their taste, and returns a personalized reading profile plus five tailored book recommendations.

## What You'll Learn

- How LangChain works (LLMs, prompts, tools, agents)
- How to create tools using the `@tool` decorator
- How an agent decides which tools to call and in what order
- How `PromptTemplate` shapes LLM output
- How the agent's tool-calling loop works (think -> act -> observe -> repeat)

## How It Works

```
User provides: favourite genres, 2-3 books they've enjoyed, and a desired mood
       |
       v
  [Tool 1: analyze_reading_preferences] --> produces a concise reading profile and preference tags
       |
       v
  [Tool 2: recommend_books] --> returns 5 personalized book recommendations (title, author, synopsis, why it suits the reader)
       |
       v
  Final recommendations returned to user
```

## Prerequisites

- Python 3.10 or higher
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/NisargKadam/Langchain_sample_project.git
cd Langchain_sample_project
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Copy the example env file and add your real key:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder with your actual OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

## Run

```bash
python BookRecommendationAgent.py
```

You'll see an interactive prompt that asks for:

- Your favourite genres (comma-separated)
- 2–3 books you've enjoyed (comma-separated)
- The mood or theme you want (e.g., "something uplifting")

The agent will:
- Use `analyze_reading_preferences` to produce a short reading profile and tags
- Use `recommend_books` to generate a numbered list of 5 personalized recommendations

Type 'quit' to exit.

## Example

**Input (interactive prompts):**
```
Genres: literary fiction, historical fiction
Books you've enjoyed: The Night Watchman (Louise Erdrich), The Goldfinch (Donna Tartt)
Mood: something moving and reflective
```

**Output (Tool 1 — reading profile):**
```
PROFILE: You prefer lyrical, character-driven literary fiction with rich historical detail and introspective themes. Pacing tends to be measured and immersive, favoring deep psychological development over fast plot twists. You gravitate toward morally complex protagonists and intergenerational casts who navigate memory, identity, and loss.
TAGS: lyrical, character-driven, historical detail, slow-burn, introspective, intergenerational, complex protagonists
```

**Output (Tool 2 — recommendations):**
```
1. [Title] by [Author]
     Synopsis: 15-20 word one-line synopsis.
     Why it suits you: Personalized reason connecting book elements to the profile.

2. ... (continue for 5 books)
```

## Project Structure

```
.
├── BookRecommendationAgent.py   # Main agent code (analyze + recommend tools)
├── requirements.txt             # Python dependencies
├── .env.example                 # API key template
├── .gitignore                   # Keeps secrets and venv out of git
└── README.md                    # This file
```

## Tech Stack

- [LangChain](https://python.langchain.com/) - Framework for building LLM applications
- [OpenAI Chat models] - The LLM powering the agent via `ChatOpenAI` wrapper
- [python-dotenv](https://pypi.org/project/python-dotenv/) - Environment variable management
