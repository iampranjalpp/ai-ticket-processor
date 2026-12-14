import json
from typing import Literal
from google import genai
from google.genai import types
from pydantic import BaseModel, ValidationError
from SupportTicket import SupportTicket
from dotenv import load_dotenv

load_dotenv()


class TicketAnalysis(BaseModel):
    summary: str
    priority: Literal["High", "Medium", "Low"]


class TicketAnalyzer:
    DEFAULT_MODEL = "gemini-3.5-flash-lite"
    VALID_PRIORITIES = ("High", "Medium", "Low")

    def __init__(self, model_name=None):
        self.client = genai.Client()
        self.model = model_name or self.DEFAULT_MODEL

    def classify_ticket(self, ticket):
        prompt = (
            "Classify the priority of this customer support ticket.\n"
            "Respond with ONLY one word: High, Medium, or Low.\n\n"
            f"{ticket.format_ticket()}"
        )
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            label = (response.text or "").strip().capitalize()
            if label in self.VALID_PRIORITIES:
                return label
            return "Medium"
        except Exception as e:
            print(f"Classification error for ticket {ticket.id}: {e}")
            return "Medium"

    def analyze_ticket(self, ticket) -> dict:
        prompt = (
            "Analyze this customer support ticket.\n"
            "Return a concise one-line plain-text summary (no markdown) "
            "and classify priority as High, Medium, or Low.\n\n"
            f"{ticket.format_ticket()}"
        )
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=TicketAnalysis,
            ),
        )

        if response.parsed is not None:
            return response.parsed.model_dump()

        if not response.text:
            raise ValueError("Empty response received from Gemini.")

        try:
            data = json.loads(response.text)
            return TicketAnalysis.model_validate(data).model_dump()
        except (json.JSONDecodeError, ValidationError) as e:
            raise ValueError(f"Invalid structured JSON from Gemini: {e}") from e