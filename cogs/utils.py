import discord
from discord.ext import commands
import datetime
import asyncio
import sqlite3
import wolframalpha
import os
from dotenv import load_dotenv
import json
import requests

load_dotenv()
WOLF = os.getenv("wolf_api")


class Utility(commands.Cog, name="utility"):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE| UTIL |READY')

    #commands
    @commands.command(aliases=["cf"], help="Get live data for Covid-19")
    async def coinfo(self, ctx, country_code):
        r = requests.get(f'https://www.trackcorona.live/api/countries/{country_code}')
        text_json = json.loads(r.text)
        last_update = text_json["data"][0]["updated"]
        cases = text_json["data"][0]["confirmed"]
        deaths = text_json["data"][0]["dead"]
        recovered = text_json["data"][0]["recovered"]
        country = text_json["data"][0]["location"]

        if country_code == "all":
            confirmed = []
            dead = []
            recovereds = []
            for number in range(0, 230):
                confirmed.append(text_json["data"][int(number)]["confirmed"])
                dead.append(text_json["data"][int(number)]["dead"])
                recovereds.append(text_json["data"][int(number)]["recovered"])

            embed = discord.Embed(
                title=f'The Latest Update on COVID-19, World', description=f"Planet:`Earth`"
                                                                                 f"", color=0xD5D6D7)
            embed.set_thumbnail(
                url='https://www.blopeur.com/assets/img/blog/covid.gif')
            embed.add_field(name="Deaths:", value=f'```{sum(dead)}```')
            embed.add_field(name="Confirmed cases:", value=f'```{sum(confirmed)}```')
            embed.add_field(name="Recovered :", value=f'```{sum(recovereds)}```')

            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(
                title=f'The Latest Update on COVID-19, {country}', description=f"Last updated:`{last_update}`"
                                                                                 f"", color=0xD5D6D7)
            embed.set_thumbnail(
                url='https://www.blopeur.com/assets/img/blog/covid.gif')
            embed.add_field(name="Deaths:", value=f'```{deaths}```')
            embed.add_field(name="Confirmed cases:", value=f'```{cases}```')
            embed.add_field(name="Recovered :", value=f'```{recovered}```')
            await ctx.send(embed=embed)

    @coinfo.error
    async def coinfo_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = discord.Embed(description=f"{ctx.author.mention}\n***Yikes!! the country you searched for isn't \n"
                                              f"available***\nAlso make sure that <country> is a domain name and is #provided\n___[Check here]("
                                              f"https://www.worldstandards.eu/other/tlds/) "
                                              f"to make sure that you typed it correctly___", color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(description=f"{ctx.author.mention}\n***Yikes!! the country you searched for isn't \n"
                                              f"available***\nAlso make sure that <country> is a domain nameand is #provided\n___[Check here]("
                                              f"https://www.worldstandards.eu/other/tlds/) "
                                              f"to make sure that you typed it correctly___", color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            raise error

    @commands.command(aliases=['e'], help='Send an embed to the specified channel')
    async def embed(self, ctx, channel: discord.TextChannel = None, *, message):
        embed = discord.Embed(description=f'{message}', color=0xD5D6D7, timestamp=datetime.datetime.utcnow())
        embed.set_footer(icon_url=ctx.author.avatar_url, text=f'By:{ctx.author.name}')
        await channel.send(embed=embed)

    @embed.error
    async def embed_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(description=f'Pls provide the following inputs {ctx.command.signature}',
                                  color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(description=f'Pls provide the following inputs {ctx.command.signature}',
                                  color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.ChannelNotFound):
            embed = discord.Embed(description='Pls make sure that the channel exists in your server', color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    # polls system
    @commands.command(aliases=['p'], help='Creates a poll')
    async def poll(self, ctx, length: int, option1: str, option2: str, *, question: str):
        member = ctx.author
        embed = discord.Embed(
            description=f'1️⃣ {option1} \n\n2️⃣ {option2}\n', color=0xD5D6D7, timestamp=datetime.datetime.utcnow())
        embed.set_author(name=f'Question:\n{question} ?')
        embed.set_footer(
            text=f'Poll by:{member.name}', icon_url=f'{member.avatar_url}')
        msg = await ctx.send(embed=embed)
        await msg.add_reaction('1️⃣')
        await msg.add_reaction('2️⃣')
        a = await ctx.send(f'`This poll will last for {length} seconds`')
        # this asyncio sleeping created the issue
        await asyncio.sleep(length)

        # After the edit
        m = msg.id
        m_id = await msg.channel.fetch_message(msg.id)
        reactions = {str(r): r.count for r in m_id.reactions}
        # print(reactions)
        op1count, op2count, *_ = reactions.values()
        # print(op1count)
        # print(op2count)
        m = msg.id
        embed = discord.Embed(
            description=f'1️⃣ : {option1} ({str(op1count - 1)}) votes\n\n2️⃣ : {option2} ({str(op2count - 1)}) votes',
            color=0xD5D6D7, timestamp=datetime.datetime.utcnow())
        embed.set_author(name='Poll results:')
        embed.set_footer(
            text=f'Was created by:{str(member.name)}', icon_url=f'{str(member.avatar_url)}')
        await msg.edit(embed=embed)
        await msg.clear_reactions()
        await a.edit(content='`Poll has ended.`')

    @poll.error
    async def poll_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                description='Pls make sure that you have provided all inputs\n<length>, <option1>, <option2>, <question>\nEx:\n`x-p 1234 tom jerry Who is better`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                description='Pls make sure that you have provided all inputs\n<length>, <option1>, <option2>, <question>\nEx:\n`x-p 1234 tom jerry Who is better`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.group(aliases=['n'], help='Notes Command', invoke_without_command=True)
    async def note(self, ctx):
        embed = discord.Embed(title="Notes", description='**Opn** - `x-note open <no.>`\n'
                                                         '**New** - `x-note add <text>`\n'
                                                         '**Del** - `x-note del <no.>`', color=0xD5D6D7)
        await ctx.send(embed=embed)

    @note.command(aliases=['o'], help="Open a note")
    async def open(self, ctx, number:int):
        conn = sqlite3.connect('notes.db')
        c = conn.cursor()
        # To Add Notes And NEw Users
        c.execute(f"SELECT id FROM note WHERE id = {ctx.author.id}")
        id = c.fetchone()
        c.execute(f"SELECT user FROM note WHERE id = {ctx.author.id}")
        user = c.fetchone()
        # To View Notes
        c.execute(f'SELECT One FROM note WHERE id = {ctx.author.id}')
        one = c.fetchone()
        c.execute(f'SELECT Two FROM note WHERE id = {ctx.author.id}')
        two = c.fetchone()
        c.execute(f'SELECT Three FROM note WHERE id = {ctx.author.id}')
        three = c.fetchone()
        c.execute(f'SELECT Four FROM note WHERE id = {ctx.author.id}')
        four = c.fetchone()
        c.execute(f'SELECT Five FROM note WHERE id = {ctx.author.id}')
        five = c.fetchone()
        c.execute(f'SELECT Six FROM note WHERE id = {ctx.author.id}')
        six = c.fetchone()
        c.execute(f'SELECT Seven FROM note WHERE id = {ctx.author.id}')
        seven = c.fetchone()
        c.execute(f'SELECT Eight FROM note WHERE id = {ctx.author.id}')
        eight = c.fetchone()
        c.execute(f'SELECT Nine FROM note WHERE id = {ctx.author.id}')
        nine = c.fetchone()
        c.execute(f'SELECT Ten FROM note WHERE id = {ctx.author.id}')
        ten = c.fetchone()

        if number == 1:
            if one is not None or one != (None,):
                await ctx.send(*one)
        elif number == 2:
            if two is not None or two != (None,):
                await ctx.send(*two)
        elif number == 3:
            if three is not None or three != (None,):
                await ctx.send(*three)
        elif number == 4:
            if four is not None or four != (None,):
                await ctx.send(*four)
        elif number == 5:
            if five is not None or five != (None,):
                await ctx.send(*five)
        elif number == 6:
            if six is not None or six != (None,):
                await ctx.send(*six)
        elif number == 7:
            if seven is not None or seven != (None,):
                await ctx.send(*seven)
        elif number == 8:
            if eight is not None or eight != (None,):
                await ctx.send(*eight)
        elif number == 9:
            if nine is not None or nine != (None,):
                await ctx.send(*nine)
        elif number == 10:
            if ten is not None or ten != (None,):
                await ctx.send(*ten)

        conn.commit()
        conn.close()

    @open.error
    async def open_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature} \nEx:`x-note open 1`')
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature} \nEx:`x-note open 1`')
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @note.command(aliases=['a'], help='Add a short note that can be later viewed with the note command')
    async def add(self, ctx, *, text):
        # if len(text) > 1000:
        #     embed = discord.Embed(description=f'Yikes this note can only store `1000 chars` and yours is `{len(text)} chars` long', color=0xA33B29)
        #     embed.set_footer(text="You can add images to a note, just copy the 'image address'")
        #     await ctx.send(embed=embed)
        # else:
        conn = sqlite3.connect('notes.db')
        c = conn.cursor()
        c.execute(f"SELECT id FROM note WHERE id = {ctx.author.id}")
        id = c.fetchone()
        c.execute(f'SELECT One FROM note WHERE id = {ctx.author.id}')
        one = c.fetchone()
        c.execute(f'SELECT Two FROM note WHERE id = {ctx.author.id}')
        two = c.fetchone()
        c.execute(f'SELECT Three FROM note WHERE id = {ctx.author.id}')
        three = c.fetchone()
        c.execute(f'SELECT Four FROM note WHERE id = {ctx.author.id}')
        four = c.fetchone()
        c.execute(f'SELECT Five FROM note WHERE id = {ctx.author.id}')
        five = c.fetchone()
        c.execute(f'SELECT Six FROM note WHERE id = {ctx.author.id}')
        six = c.fetchone()
        c.execute(f'SELECT Seven FROM note WHERE id = {ctx.author.id}')
        seven = c.fetchone()
        c.execute(f'SELECT Eight FROM note WHERE id = {ctx.author.id}')
        eight = c.fetchone()
        c.execute(f'SELECT Nine FROM note WHERE id = {ctx.author.id}')
        nine = c.fetchone()
        c.execute(f'SELECT Ten FROM note WHERE id = {ctx.author.id}')
        ten = c.fetchone()

        if id is None or id == (None,):
            data = ("INSERT INTO note(user, id) VALUES(?, ?)")
            val = (str(ctx.author), str(ctx.author.id))
            c.execute(data, val)

        if one is None or one == (None,):
            data = ("UPDATE note SET One = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `1/10`')
        elif two is None or two == (None,):
            data = ("UPDATE note SET Two = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `2/10`')
        elif three is None or three == (None,):
            data = ("UPDATE note SET Three = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `3/10`')
        elif four is None or four == (None,):
            data = ("UPDATE note SET Four = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `4/10`')
        elif five is None or five == (None,):
            data = ("UPDATE note SET Five = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `5/10`')
        elif six is None or six == (None,):
            data = ("UPDATE note SET Six = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `6/10`')
        elif seven is None or seven == (None,):
            data = ("UPDATE note SET Seven = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `7/10`')
        elif eight is None or eight == (None,):
            data = ("UPDATE note SET Eight = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `8/10`')
        elif nine is None or nine == (None,):
            data = ("UPDATE note SET Nine = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `9/10`')
        elif ten is None or ten == (None,):
            data = ("UPDATE note SET Ten = ? WHERE id = ?")
            val = (text, ctx.author.id)
            c.execute(data, val)
            await ctx.send(f'Added note `10/10`')

        else:
            embed = discord.Embed(
                description=f'Oof `10/10` notes are full\n Would u like to delete one? Type `x-delnote <number>`',
                color=0xCD523C)
            await ctx.send(embed=embed)

    

        conn.commit()
        conn.close()

    @add.error
    async def add_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature} \nEx:`x-note add https://tenor.com/view/mission-to-mars-mars-server-gif-20889921`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        if isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}  \nEx:`x-note add https://tenor.com/view/mission-to-mars-mars-server-gif-20889921`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @note.command(aliases=['del', 'd'], help='To delete a note')
    async def delete(self, ctx, number: int):
        conn = sqlite3.connect('notes.db')
        c = conn.cursor()
        c.execute(f"SELECT user FROM note WHERE id = {ctx.author.id}")
        user = c.fetchone()
        c.execute(f'SELECT One FROM note WHERE id = {ctx.author.id}')
        one = c.fetchone()
        c.execute(f'SELECT Two FROM note WHERE id = {ctx.author.id}')
        two = c.fetchone()
        c.execute(f'SELECT Three FROM note WHERE id = {ctx.author.id}')
        three = c.fetchone()
        c.execute(f'SELECT Four FROM note WHERE id = {ctx.author.id}')
        four = c.fetchone()
        c.execute(f'SELECT Five FROM note WHERE id = {ctx.author.id}')
        five = c.fetchone()
        c.execute(f'SELECT Six FROM note WHERE id = {ctx.author.id}')
        six = c.fetchone()
        c.execute(f'SELECT Seven FROM note WHERE id = {ctx.author.id}')
        seven = c.fetchone()
        c.execute(f'SELECT Eight FROM note WHERE id = {ctx.author.id}')
        eight = c.fetchone()
        c.execute(f'SELECT Nine FROM note WHERE id = {ctx.author.id}')
        nine = c.fetchone()
        c.execute(f'SELECT Ten FROM note WHERE id = {ctx.author.id}')
        ten = c.fetchone()

        if number > 10:
            await ctx.send(f'{number}/10 doesnt exist')
        else:
            if number == 1:
                if one is None or one == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif one is not None or one != (None,):
                    c.execute(f"UPDATE note SET One = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `1/10`')
            elif number == 2:
                if two is None or two == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif two is not None or two != (None,):
                    c.execute(f"UPDATE note SET Two = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `2/10`')
            elif number == 3:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Three = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `3/10`')
            elif number == 4:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Four = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `4/10`')
            elif number == 5:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Five = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `5/10`')
            elif number == 6:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Six = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `6/10`')
            elif number == 7:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Seven = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `7/10`')
            elif number == 8:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Eight = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `8/10`')
            elif number == 9:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Nine = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `9/10`')
            elif number == 10:
                if three is None or three == (None,):
                    embed = discord.Embed(description=f'Hmm but that note is empty..', color=0xA33B29)
                    await ctx.send(embed=embed)
                elif three is not None or three != (None,):
                    c.execute(f"UPDATE note SET Ten = null WHERE id = {ctx.author.id}")
                    await ctx.send(f'Deleted note `10/10`')

        conn.commit()
        conn.close()

    @delete.error
    async def delete_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature} \nEx:`x-note del 1`', color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature} \nEx:`x-note del 1`', color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    # @commands.command(aliases=['gg'], help='Searches using google max_searches->5')
    # @commands.cooldown(1, 15, commands.BucketType.user)
    # async def google(self, ctx, noofsearch: int, *, query):
    #     await ctx.send('We r rlly sry but this command is under maintenance:(')
    #     # if noofsearch <= 5:
    #     #     for i in search(query, tld='com', num=noofsearch, stop=noofsearch, pause=2):
    #     #         await ctx.send(i)
    #     #     await ctx.send(f'```Here\'s the {noofsearch} results for your search```')
    #     # else:
    #     #     await ctx.send('Bruh, common sense you will destroy the server if u ask for more than ***5*** searches')
    #
    # @google.error
    # async def google_error(self, ctx, error):
    #     if isinstance(error, commands.CommandOnCooldown):
    #         embed = discord.Embed(
    #             description=f'Pls wait {ctx.author.name} you are on a %.2fs cooldown' % error.retry_after,
    #             color=0xA33B29)
    #         await ctx.send(embed=embed)
    #
    #     elif isinstance(error, commands.MissingRequiredArgument):
    #         embed = discord.Embed(description=f'Pls provide an input for <noofsearch> <query>\nEx:`x-gg 1 cat vids`',
    #                               color=discord.Colour.orange())
    #         await ctx.send(embed=embed)
    #
    #     elif isinstance(error, commands.BadArgument):
    #         embed = discord.Embed(description=f'Pls provide an input for <noofsearch> <query>\nEx:`x-gg 1 cat vids`',
    #                               color=discord.Colour.orange())
    #         await ctx.send(embed=embed)
    #
    #     else:
    #         channel = self.bot.get_channel(822157424303407114)
    #         await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['wa'], help='Get help with WolframAlpha')
    @commands.cooldown(1, 5, commands.BucketType.user)
    async def wolframalpha(self, ctx, *, query):
        APP_ID = WOLF
        client = wolframalpha.Client(APP_ID)

        req = client.query(query)
        res = next(req.results).text

        await ctx.send(res)

    @wolframalpha.error
    async def wolframAlpha_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = discord.Embed(description='Sorry theres no info on the query you requested',
                                  color=discord.Colour.blurple())
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandOnCooldown):
            embed = discord.Embed(
                description=f'Pls wait {ctx.author.name} you are on a %.2fs cooldown' % error.retry_after,
                color=0xA33B29)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(description='Pls provide an input for <query>\n Ex:`x-wa hello`',
                                  color=discord.Colour.orange())
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['sinfo'])
    async def serverinfo(self, ctx):
        # Finding online members
        # onmems = sum(member.status == discord.Status.online and not member.bot for member in ctx.guild.members)
        onmems = sum(member.status == discord.Status.online for member in ctx.guild.members)
        ofmems = sum(member.status == discord.Status.offline for member in ctx.guild.members)
        dnmems = sum(member.status == discord.Status.dnd for member in ctx.guild.members)
        idmems = sum(member.status == discord.Status.idle for member in ctx.guild.members)
        # Findin no. of bots
        bots = [member for member in ctx.guild.members if member.bot]
        # AEmojis
        aemoji = ''
        emoji = ''
        for i in ctx.guild.emojis:
            dang = str(i)
            if dang[:2] == '<a':
                aemoji += f'<a:{i.name}:{i.id}>'
                # await ctx.send(f'<a:{i.name}:{i.id}>')
            else:
                # await ctx.send(f'<:{i.name}:{i.id}>')
                emoji += f'<:{i.name}:{i.id}>'


        # Main embed

        embed = discord.Embed(title=f'About: {ctx.guild.name}', description=f'`Owned By:{ctx.guild.owner}`',
                              color=0xD5D6D7)
        embed.set_thumbnail(url=ctx.guild.icon_url)
        embed.add_field(name='Members', value=f'{int(ctx.guild.member_count) - int(len(bots))}')
        embed.add_field(name='Bots:', value=f'{len(bots)}')
        embed.add_field(name='Status:',
                        value=f' <:away:313956277220802560> {idmems}, <:online:313956277808005120> {onmems}, <:offline:313956277237710868> {ofmems}, <:dnd:313956276893646850> {dnmems}')
        hmm = str(ctx.guild.region)
        embed.add_field(name='Region:', value=f'{ctx.guild.region} :flag_{hmm[:2]}:')
        embed.add_field(name='Roles:', value=f'{len(ctx.guild.roles)}')
        embed.add_field(name='Created At:', value=f'{ctx.guild.created_at}')

        await ctx.send(embed=embed)
        await ctx.send(f'`Anim Emojis:`\n{aemoji}')
        await ctx.send(f'`Static Emojis:`\n{emoji}')

    @commands.command(aliases=['sav'], help='Server Avatar')
    async def serverav(self, ctx):
        embed = discord.Embed(title='Server Avatar', color=0xD5D6D7)
        embed.set_image(url=ctx.guild.icon_url)
        await ctx.send(embed=embed)

    @commands.command(aliases=['av'], help='Member Avatar')
    async def memberav(self, ctx, member: discord.Member = None):
        if member is None:
            embed = discord.Embed(title='Member Avatar', color=0xD5D6D7)
            embed.set_image(url=ctx.author.avatar_url)
            await ctx.send(embed=embed)
        else:
            embed = discord.Embed(title='Member Avatar', color=0xD5D6D7)
            embed.set_image(url=member.avatar_url)
            await ctx.send(embed=embed)

    @commands.command(aliases=['el'], help='Shows a list of emojis with their ids')
    async def e_list(self, ctx):
        input = discord.Embed(title='Emoji List',description="", color=0xD5D6D7)
        for i in ctx.guild.emojis:
            input.description += f'__**{i.name}**:{i.id}__\n'
        await ctx.send(embed=input)

def setup(bot):
    bot.add_cog(Utility(bot))