import quart
import os
import requests
from dotenv import load_dotenv

load_dotenv()
session = os.getenv("quart_key")
app = quart.Quart(" ")
app.secret_key = bytes(f"{session}", "utf-8")
