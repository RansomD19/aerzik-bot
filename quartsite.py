

import discord
from discord.ext import commands
from routes.web import app
from quart import Quart, redirect, url_for, render_template, request
from quart_discord import DiscordOAuth2Session, requires_authorization, Unauthorized
from dotenv import load_dotenv
import sqlite3
import os

PREFIX = ["a-", "A-"]

bot = commands.Bot(command_prefix=PREFIX, intents=discord.Intents.all())

load_dotenv()
TOKEN = os.getenv("dsc_token")
RI = os.getenv("RI")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
session = os.getenv("quart_key")

app = Quart(__name__)

# Initializing the Quart Website
app.secret_key = f'{session}'
os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "true"
app.config["DISCORD_CLIENT_ID"] = f'{CLIENT_ID}'
app.config["DISCORD_CLIENT_SECRET"] = f'{CLIENT_SECRET}'
app.config["DISCORD_REDIRECT_URI"] = f'{RI}'
app.config["DISCORD_BOT_TOKEN"] = f'{TOKEN}'

discordd = DiscordOAuth2Session(app)


@app.route("/")
async def home():
    logged = ''
    if await discordd.authorized:
        logged = True
    return await render_template("index.html", logged=logged)


@app.route("/login/")
async def login():
    return await discordd.create_session(scope=["identity", "guilds"])


@app.route("/logout/")
async def logout():
    discordd.revoke()
    return redirect(url_for(".home"))


@app.route("/me/")
async def me():
    user = await discordd.feth_user()
    return redirect(url_for(".home"))


@app.route("/callback/")
async def callback():
    await discordd.callback()
    try:
        return redirect("bot.url")
    except:
        return redirect(url_for(".me"))


@app.errorhandler(Unauthorized)
async def redirect_unauthorized(e):
    bot.url = request.url
    return redirect(url_for(".login"))


if __name__ == '__main__':
    # app.run(host="0.0.0.0", port=PORT, debug=True)
    app.run(host="0.0.0.0", debug=True)
print("hello there")
