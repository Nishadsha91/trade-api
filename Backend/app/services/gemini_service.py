
import os
from fastapi import HTTPException
from groq import Groq


class GeminiService:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise HTTPException(
                status_code=500,
                detail="GROQ_API_KEY is not configured."
            )

        self.client = Groq(api_key=api_key)

    async def analyze(self, sector, headlines):

        news = "\n".join([f"- {headline}" for headline in headlines]) or "- No recent headlines found."

        prompt = f"""
You are a financial analyst focused on Indian market sectors.

Analyze the following news about the Indian {sector} sector.

News Headlines:
{news}

Return ONLY markdown using this structure:

# {sector} Analysis
## Market Trends
## Trade Opportunities
## Risks
## Summary
"""

        try:

            response = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "Provide concise financial analysis."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.4
            )

            content = response.choices[0].message.content

            if not content:
                raise HTTPException(
                    status_code=502,
                    detail="AI service returned empty response."
                )

            return content

        except Exception as e:

            print("GROQ ERROR:", e)

            raise HTTPException(
                status_code=502,
                detail="Failed to generate analysis from AI service."
            )