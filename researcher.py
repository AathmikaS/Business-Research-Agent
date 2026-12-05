
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

def research_business(business_name):

    print(f"\nResearching {business_name}...")
    print("Searching public sources. Please wait...\n")

    prompt = f"""
    Research the business named: {business_name}

    Search the internet and prepare reliable findings.

    Find the following information:

    1. What products or services does the business sell?
    2. Who are its target customers?
    3. What is its online presence?
       - Official website
       - Social media platforms
       - LinkedIn presence

    4. Suggest 3 realistic growth ideas for this business.

    IMPORTANT RULES:

    - Use information from public sources.
    - Prefer official websites and reliable sources.
    - Include clickable citations for factual claims.
    - Do not invent information.
    - Clearly mark information that could not be verified.
    - Separate verified facts from assumptions.
    - If information is unavailable, write "Not publicly verified".
    - Keep the report within approximately one page.

    Format the result as a professional business research brief.
    """

    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return "Research failed: OPENAI_API_KEY is missing. Add your API key to the .env file."

        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model="gpt-6.2-astra",
            tools=[
                {
                    "type": "web_search",
                    "search_context_size": "high"
                }
            ],
            tool_choice="required",
            include=["web_search_call.action.sources"],
            input=prompt
        )

        return response.output_text

    except Exception as error:
        # Give a useful next step for the most common account configuration issue.
        if getattr(error, "status_code", None) == 429:
            return (
                "Research failed: the OpenAI API account has no available credits or has "
                "reached its spending limit. Add credits or raise the project limit at "
                "https://platform.openai.com/settings/organization/billing/ and try again."
            )
        return f"Research failed: {error}"
