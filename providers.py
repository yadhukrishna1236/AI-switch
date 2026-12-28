import os
from abc import ABC, abstractmethod

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from groq import APIError, Groq

load_dotenv()


class ProviderError(Exception):
    """Raised when any AI provider fails."""


class BaseProvider(ABC):
    @abstractmethod
    def send(self,messages):
        pass

class GroqProvider(BaseProvider):
    model="openai/gpt-oss-20b"

    def send(self, messages):
        key=os.getenv("GROQ_API_KEY")
        if not key:
            raise ProviderError("GROQ_API_KEY is missing")

        try:
            response=Groq(api_key=key).chat.completions.create(
                model=self.model, messages=messages
            )
        except APIError as e:
            raise ProviderError(f"Groq failed: {e}")

        text=response.choices[0].message.content
        return {"text": text, "provider": "groq", "model": self.model}


class GeminiProvider(BaseProvider):
    model="gemini-helium"

    def send(self, messages):
        key=os.getenv("GEMINI_API_KEY")
        if not key:
            raise ProviderError("GEMINI_API_KEY is missing")

        contents=[]
        for message in messages:
            role="model" if message["role"] == "assistant" else "user"
            part=types.Part(text=message["content"])
            contents.append(types.Content(role=role, parts=[part]))

        try:
            client=genai.Client(api_key=key)
            response=client.models.generate_content(
                model=self.model,contents=contents
            )
        except errors.APIError as e:
            raise ProviderError(f"Gemini failed:{e}")

        return {"text":response.text,"provider":"gemini","model":self.model}

def get_provider(name):
    providers={"groq": GroqProvider, "gemini": GeminiProvider}
    if name not in providers:
        raise ProviderError(f"Unknown provider: {name}")
    return providers[name]()