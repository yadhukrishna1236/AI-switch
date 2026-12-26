import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role":"user","content":"who is father of india"}
    ],
    stream=True,

)

#print(response.choices[0].message.content)
for chunk in response:
    piece = chunk.choices[0].delta.content or ""
    print(piece, end="", flush=True)

print()  
