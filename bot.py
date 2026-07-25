import openai

client = openai.OpenAI(
    base_url="http://localhost:11434/v1",  # если бот и модель на одном компьютере
    api_key="ollama"  # можно любое значение, Ollama не проверяет
)
MODEL_NAME = "eva"  # или имя, которое ты задал в ollama create
