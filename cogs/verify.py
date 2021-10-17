import discord
from discord.ext import commands
from datetime import datetime as dt
import asyncio
import random


class ComingSoon(commands.Cog, name='verify'):
    """
    Any guesses on wuts comin up?
    """

    def __init__(self, bot):
        self.bot = bot

    # events
    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE|  VER |READY')


def setup(bot):
    bot.add_cog(ComingSoon(bot))
