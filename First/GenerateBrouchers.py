import os
import json
from dotenv import load_dotenv
from openai import OpenAI
import sys
from pathlib import Path

# Initialize and constants
# Resolve the project root independently of the current working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Utility.scraper import fetch_website_links, fetch_website_contents

ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=ENV_FILE, override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
MODEL = "gemini-4-hydrogen"

def get_gemini_client():
    """Create the Gemini-compatible OpenAI client when it is needed."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY was not found. Add it to the project-root .env file."
        )
    return OpenAI(base_url=GEMINI_BASE_URL, api_key=api_key)


link_system_prompt = """
You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:

{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}
"""

def get_links_user_prompt(url):
    """Build the prompt containing links found on the supplied website."""
    user_prompt = f"""
Here is the list of links on the website {url} -
Please decide which of these are relevant web links for a brochure about the company, 
respond with the full https URL in JSON format.
Do not include Terms of Service, Privacy, email links.

Links (some might be relative links):

"""
    links = fetch_website_links(url)
    user_prompt += "\n".join(links)
    return user_prompt

def select_relevant_links(url):
    """Ask the model to select useful company links."""
    print(f"Selecting relevant links for {url} by calling {MODEL}")
    gemini = get_gemini_client()
    response = gemini.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": link_system_prompt},
            {"role": "user", "content": get_links_user_prompt(url)}
        ],
        response_format={"type": "json_object"}
    )
    result = response.choices[0].message.content
    if not result:
        raise RuntimeError("The model returned an empty response while selecting links.")

    links = json.loads(result)
    print(f"Found {len(links.get('links', []))} relevant links")
    return links
    # print(f"Found {len(links['links'])} relevant links")


def fetch_page_and_all_relevant_links(url):
    """Fetch the landing page and all links selected by the model."""
    contents = fetch_website_contents(url)
    relevant_links = select_relevant_links(url)

    result = f"## Landing Page:\n\n{contents}\n## Relevant Links:\n"
    # for link in relevant_links['links']:
    #     result += f"\n\n### Link: {link['type']}\n"
    #     result += fetch_website_contents(link["url"])
    # return result
    for link in relevant_links.get("links", []):
        result += f"\n\n### Link: {link['type']}\n"
        result += fetch_website_contents(link["url"])
    return result


# brochure_system_prompt = """
# You are an assistant that analyzes the contents of several relevant pages from a company website
# and creates a short brochure about the company for prospective customers, investors and recruits.
# Respond in markdown without code blocks.
# Include details of company culture, customers and careers/jobs if you have the information.
# """

# Or uncomment the lines below for a more humorous brochure - this demonstrates how easy it is to incorporate 'tone':

brochure_system_prompt = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short, humorous, entertaining, witty brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information.
"""


def get_brochure_user_prompt(company_name, url):
    """Build the prompt containing the company name and website content."""
    user_prompt = f"""
You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages;
use this information to build a short brochure of the company in markdown without code blocks.\n\n
"""
    user_prompt += fetch_page_and_all_relevant_links(url)
    user_prompt = user_prompt[:5_000] # Truncate if more than 5,000 characters
    return user_prompt

# def create_brochure(company_name, url):
#     """Generate and return brochure Markdown for the calling UI."""
#     gemini = get_gemini_client()
#     response = gemini.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "system", "content": brochure_system_prompt},
#             {"role": "user", "content": get_brochure_user_prompt(company_name, url)}
#         ],
#     )
#     result = response.choices[0].message.content
#     if not result:
#         raise RuntimeError("The model returned an empty brochure.")
#     return result

def create_brochure(company_name, url):
    user_prompt = get_brochure_user_prompt(company_name, url)

    stream = get_gemini_client().chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": brochure_system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        stream=True
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            yield content