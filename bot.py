import telebot
from openai import OpenAI
import os

TELEGRAM_TOKEN = "ТВОЙ_ТОКЕН_ОТ_BOTFATHER"   # замени на свой

bot = telebot.TeleBot(8976184262:AAGx7PSieYbvNkoE75ps258U1Ohh91SPqkw)

# ====== ПОДКЛЮЧЕНИЕ К ЛОКАЛЬНОЙ МОДЕЛИ ======
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)
MODEL_NAME = "eva"
