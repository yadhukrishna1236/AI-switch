from db import add_message, create_conversation, get_messages

chat_id = create_conversation()
add_message(chat_id, "user", "Hi")
add_message(chat_id, "assistant", "Hello!", "groq", "openai/gpt-oss-20b")

print(get_messages(chat_id))