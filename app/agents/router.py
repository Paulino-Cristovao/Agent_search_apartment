"""AI Router Agent to intelligently decide which scraping agents to execute."""

import json
from openai import AsyncOpenAI
from app.core.config import get_settings

settings = get_settings()

class RouterAgent:
    """Uses LLM to evaluate search criteria and select the most appropriate scraping agents."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        self.model = "gpt-4o-mini"
        
        self.available_agents = [
            "LeboncoinAgent",
            "SeLogerAgent",
            "BieniciAgent",
            "MockDataAgent"
        ]



    async def route(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> list[str]:
        """A faster implementation of routing."""
        prompt = (
            f"You are a router. Based on: Region: {region}, Max Price: {max_price}, Min Rooms: {min_rooms}, Min Surface: {min_surface}.\n"
            f"Return a JSON object with a key 'agents' containing a list of strings from: {self.available_agents}.\n"
            f"Always include MockDataAgent. If max_price < 800 or region is not Paris, include LeboncoinAgent. If max_price >= 800 or region is Paris, include SeLogerAgent and BieniciAgent."
        )
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                response_format={ "type": "json_object" }
            )
            data = json.loads(response.choices[0].message.content)
            selected = data.get("agents", self.available_agents)
            # Ensure valid active agents only
            return [a for a in selected if a in self.available_agents]
        except Exception as e:
            print(f"RouterAgent Error: {e}")
            return self.available_agents
