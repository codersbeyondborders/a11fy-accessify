import asyncio
import os
import json
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import requests
from PIL import Image
from io import BytesIO
from urllib.parse import urljoin
from dotenv import load_dotenv
import google.generativeai as genai

# --- Configuration ---
# Load environment variables and configure the Google AI client
# This is done once when the module is imported.
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    # This provides a clear error if the .env file is missing or misconfigured.
    raise ValueError("GOOGLE_API_KEY not found. Please ensure you have a .env file in the backend folder.")
genai.configure(api_key=api_key)

AXE_CORE_CDN = "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.9.1/axe.min.js"

# --- Analyst Agent Tools ---

async def fetch(url: str) -> str:
    """
    Navigates to a URL using a headless browser and returns its full HTML content.
    This is a tool for the Analyst Agent.
    """
    if not (url.startswith('http://') or url.startswith('https://')):
        url = 'https://' + url
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(url, wait_until='networkidle', timeout=15000)
        content = await page.content()
        await browser.close()
        return content

async def audit(html_content: str) -> dict:
    """
    Audits the provided HTML content for accessibility violations using axe-core.
    This is a tool for the Analyst Agent.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.set_content(html_content)
        await page.add_script_tag(url=AXE_CORE_CDN)
        # We only return the 'violations' to keep the data clean for the agent
        results = await page.evaluate("axe.run(document, { resultTypes: ['violations'] })")
        await browser.close()
        return results