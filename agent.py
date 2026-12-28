import os
from dotenv import load_dotenv
from openai import OpenAI

class Agent:
    def __init__(self, prompt):
        load_dotenv()
        self.client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                             base_url=os.getenv("LLM_BASE_URL") or None)
        self.model = os.environ["LLM_MODEL"]
        self.messages = [{"role": "system", "content": prompt}]

    def reply(self, message):
        pending = self.messages + [{"role": "user", "content": message}]
        result = self.client.chat.completions.create(model=self.model, messages=pending)
        answer = result.choices[0].message.content
        if not answer:
            raise ValueError("Empty model response")
        self.messages = pending + [{"role": "assistant", "content": answer}]
        return answer
