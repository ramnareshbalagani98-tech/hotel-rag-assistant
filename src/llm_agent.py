from openai import OpenAI
from src.config import OPENAI_API_KEY, MODEL_NAME
from src.prompts import SYSTEM_PROMPT, build_prompt


class HotelLLMAgent:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def generate_response(self, user_query, hotels):
        prompt = build_prompt(user_query, hotels)

        response = self.client.responses.create(
            model=MODEL_NAME,
            input=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.4
        )

        return response.output_text
