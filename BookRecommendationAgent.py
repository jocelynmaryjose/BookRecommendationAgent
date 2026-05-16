import logging
import sys
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("BookRecommendationAgent")

logger.info("Starting Book Recommendation Agent...")

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key.startswith("sk-your"):
    logger.error("OPENAI_API_KEY not set! Copy .env.example to .env and add your key.")
    sys.exit(1)

logger.info("API key loaded successfully")
logger.info("All LangChain components imported")
logger.info("Initializing the LLM (OpenAI GPT)...")

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    verbose=True,
)

logger.info("LLM initialized: model=gpt-4.1-mini, temperature=0.7")
logger.info("Defining agent tools...")

@tool
def analyze_reading_preferences(genres: str, enjoyed_books: str, mood: str) -> str:
    """
    Analyze a user's reading preferences and return a concise reading profile
    plus key preference tags.

    Inputs:
    - `genres`: comma-separated favourite genres (e.g., "literary fiction, mystery")
    - `enjoyed_books`: 2-3 books the user has enjoyed (comma-separated titles/authors)
    - `mood`: current mood or theme the user wants (e.g., "something uplifting")

    Output:
    A short reading profile (3-5 sentences) describing narrative style, themes,
    pacing, and character types, followed by a line of key preference tags.
    """



    logger.info(f"[Tool: analyze_reading_preferences] Received genres: '{genres}'; enjoyed_books: '{enjoyed_books}'; mood: '{mood}'")

    recommendation_prompt = PromptTemplate(
        input_variables=["genres", "enjoyed_books", "mood"],
        template="""You are an expert literary analyst.
Given the user's favourite genres, a short list of books they enjoyed, and the mood/theme they want, identify patterns in the user's reading taste.

Inputs:
- Favourite genres: {genres}
- Books they've enjoyed: {enjoyed_books}
- Desired mood/theme: {mood}

Task:
- Identify preferred narrative style (e.g., lyrical, terse, descriptive, plot-driven)
- Identify common themes and motifs
- Describe typical pacing the user prefers (e.g., slow-burn, brisk, episodic)
- Describe character types the user gravitates toward (e.g., flawed protagonists, ensemble casts)

Output format (RETURN EXACTLY THIS FORMAT):
PROFILE: <A concise 3-5 sentence reading profile summarising narrative style, themes, pacing, and character types.>
TAGS: tag1, tag2, tag3, ...  # 5-8 short preference tags

Be specific and use evidence from the books the user provided when possible. Keep the profile focused and actionable for book recommendations.""",
    )

    formatted_prompt = recommendation_prompt.format(
        genres=genres, enjoyed_books=enjoyed_books, mood=mood
    )

    logger.info("[Tool: analyze_reading_preferences] Sending prompt to LLM...")

    response = llm.invoke(formatted_prompt)

    logger.info("[Tool: analyze_reading_preferences] Analysis complete.")
    return response.content


@tool
def recommend_books(reading_profile: str) -> str:
    """
    Recommend 5 books that closely match the user's reading profile.

    Input:
    - `reading_profile`: The reading profile output from analyze_reading_preferences tool
      (includes narrative style, themes, pacing, character types, and preference tags)

    Output:
    A numbered list of 5 book recommendations, each with:
    - Title and Author
    - One-line synopsis
    - Personalised reason why it suits this reader based on their profile
    """
    logger.info("[Tool: recommend_books] Received reading profile for book recommendations")

    recommendation_prompt = PromptTemplate(
        input_variables=["reading_profile"],
        template="""You are an expert book recommender with deep literary knowledge.

Given a reader's reading profile, recommend exactly 5 books that closely match their preferences.

Reader's Profile:
{reading_profile}

Task:
For each book, provide:
1. Title and Author
2. One-line synopsis (keep it brief, ~15-20 words)
3. Personalised reason why this book suits the reader (connect to specific elements from their profile like narrative style, themes, pacing, or character types)

Output format (RETURN EXACTLY THIS FORMAT):
1. [Title] by [Author]
   Synopsis: [one-line synopsis]
   Why it suits you: [personalised reason based on their profile]

2. [Title] by [Author]
   Synopsis: [one-line synopsis]
   Why it suits you: [personalised reason based on their profile]

... continue for all 5 books ...

Ensure each recommendation is distinct, well-matched to the profile, and genuinely suitable for the reader.""",
    )

    formatted_prompt = recommendation_prompt.format(reading_profile=reading_profile)

    logger.info("[Tool: recommend_books] Sending prompt to LLM...")

    response = llm.invoke(formatted_prompt)

    logger.info("[Tool: recommend_books] Recommendations generated successfully!")
    return response.content
        
