from providers import ProviderError, get_provider

messages = [{"role": "user", "content": "Say hello in one sentence."}]

for name in ["groq", "gemini", "wrong"]:
    try:
        print(get_provider(name).send(messages))
    except ProviderError as e:
        print("Error:", e)