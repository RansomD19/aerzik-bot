from nextcord.ext import commands
import nextcord
import sqlite3
import sys
import os
import json
import random


def restart_program():
    python = sys.executable
    os.execl(python, python, *sys.argv)


class Owner(commands.Cog, name='owner'):
    """
    These commands can only be viewed by the bot owner
    """

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE|OWNER |READY')

    @commands.command(hidden=True)
    @commands.is_owner()
    async def db(self, ctx):
        conn = sqlite3.connect("moibot.db")
        c = conn.cursor()

        c.execute("SELECT * FROM prefixes")
        thing = c.fetchall()

        await ctx.send(thing)

        conn.commit()
        conn.close()

    @commands.command(aliases=["dbg"], hidden=True)
    @commands.is_owner()
    async def debug(self, ctx, mode: str):
        if mode == "start" or mode == "s":
            self.bot.load_extension("jishaku")
            await ctx.reply("Debugging Initiated")
        elif mode == "end" or mode == "e":
            self.bot.unload_extension("jishaku")
            await ctx.reply("Debugging Ended")

    @commands.command(help='To change the playing activity of the bot', hidden=True)
    @commands.has_permissions(administrator=True)
    async def activity(self, ctx, *, activity):
        await self.bot.change_presence(activity=nextcord.Game(name=activity))
        await ctx.send(f"Bots activity changed to {activity}")

    @commands.command(help='Shuts the bot down', hidden=True)
    @commands.is_owner()
    async def shutem(self, ctx):
        await ctx.channel.send(f'{self.bot.user.name} has close down')
        await ctx.bot.close()

    @commands.command(hidden=True, aliases=['bs'])
    @commands.is_owner()
    async def botstatus(self, ctx):
        sum = 0
        for mems in ctx.bot.guilds:
            sum += mems.member_count
        embed = nextcord.Embed(title='Bot Status', color=0xD5D6D7)
        embed.add_field(
            name='Ping:', value=f'`{round(self.bot.latency * 1000, 2)}`')
        embed.add_field(name='Servers:', value=f'`{len(ctx.bot.guilds)}`')
        embed.add_field(name='Members:', value=f'`{sum}`')
        embed.add_field(name='Commands:', value=f'`{len(ctx.bot.commands)}`')
        await ctx.send(embed=embed)

    @commands.command(hidden=True, aliases=['res'])
    @commands.is_owner()
    async def restart(self, ctx):
        message = await ctx.send('[BOT]|REBOOTING|')
        restart_program()

    @commands.group(hidden=True, invoke_without_command=True)
    @commands.is_owner()
    async def update(self, ctx, *, change):
        with open("json/change.json", "w") as f:
            data = json.dump(str(change), f)
        print(data)
        await ctx.send("Added the update!")

    @commands.command(hidden=True)
    async def thanos(self, ctx):
        if ctx.author.id == 778571134634819596:
            res = ["https://tenor.com/view/thanos-winnie-the-pooh-punch-gif-12620826",
                   "https://tenor.com/view/thanos-gif-21851801"]
            await ctx.send(random.choice(res))
        else:
            await ctx.send("https://tenor.com/view/im-sorry-little-one-im-sorry-sorry-thanos-gif-22851713")


def setup(bot):
    bot.add_cog(Owner(bot))
