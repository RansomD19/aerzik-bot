# here u write the code made for fun
import nextcord
from nextcord.ext import commands
from datetime import datetime
from aiohttp import request
import random
import akinator
import datetime
from nextcord.ext.commands.errors import BadArgument
from googlesearch import search
import requests
import json
import os
from dotenv import load_dotenv
import giphy_client
from giphy_client.rest import ApiException
from pprint import pprint
import cogs.enigma as enigma

load_dotenv()
WOLF = os.getenv('wolf_api')
GIF = os.getenv('gif_api')


class Fun(commands.Cog, name="fun"):
    """
    Just some random commands to have fun with
    """

    def __init__(self, bot):
        self.bot = bot

    # events
    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE|  FUN |READY')

    # @commands.Cog.listener()
    # async def on_raw_reaction_add(self, payload):
    #     message = await self.bot.get_channel(payload.channel_id).fetch_message(payload.message_id)
    #     reactions = len(message.reactions)

    # commands
    @commands.command(help="Sends a RIP ascii art")
    async def rip(self, ctx, member: nextcord.Member = None):
        if member is None:
            await ctx.send("```                                  \n"
                           "                    _____  _____ \n"
                           "                   <     `/     |\n"
                           "                    >          ( \n"
                           "                   |   _     _  |\n"
                           "                   |  |_) | |_) |\n"
                           "                   |  | \ | |   |\n"
                           "                   |            |\n"
                           "    ______.______%_|            |_________  _____\n"
                           "  _/                                       \|     |\n"
                           f"                 \t{ctx.author.name}               \n"
                           " |_____.-._________              ____/|___________|\n"
                           "                   | * fi/ll/in |\n"
                           "                   | + 19/10/97 |\n"
                           "                   |            |\n"
                           "                   |            |\n"
                           "                   |   _        <\n"
                           "                   |__/         |\n"
                           "                    / `--.      |\n"
                           "                  %|            |%\n"
                           "              |/.%%|          -< @%%%\n"
                           "              `\%`@|     v      |@@%@%%\n"
                           "            .%%%@@@|%    |    % @@@%%@%%%%\n"
                           "      _.%%%%%%@@@@@@%%_/%\_%@@%%@@@@@@@%%%%%%\n```")
        else:
            await ctx.send("```                                  \n"
                           "                    _____  _____ \n"
                           "                   <     `/     |\n"
                           "                    >          ( \n"
                           "                   |   _     _  |\n"
                           "                   |  |_) | |_) |\n"
                           "                   |  | \ | |   |\n"
                           "                   |            |\n"
                           "    ______.______%_|            |_________  _____\n"
                           "  _/                                       \|     |\n"
                           f"                  \t{member.name}                 \n"
                           " |_____.-._________              ____/|___________|\n"
                           "                   | * fi/ll/in |\n"
                           "                   | + 19/10/97 |\n"
                           "                   |            |\n"
                           "                   |            |\n"
                           "                   |   _        <\n"
                           "                   |__/         |\n"
                           "                    / `--.      |\n"
                           "                  %|            |%\n"
                           "              |/.%%|          -< @%%%\n"
                           "              `\%`@|     v      |@@%@%%\n"
                           "            .%%%@@@|%    |    % @@@%%@%%%%\n"
                           "      _.%%%%%%@@@@@@%%_/%\_%@@%%@@@@@@@%%%%%%\n```")

    @ commands.command(aliases=['m', 'moc', 'moscd'], help='Decrypts and encrypts to and from morse code')
    async def morsecode(self, ctx, mode, *, secret):
        try:
            m = secret.upper()
            MORSE_CODE_DICT = {'A': '.-', 'B': '-...',
                               'C': '-.-.', 'D': '-..', 'E': '.',
                               'F': '..-.', 'G': '--.', 'H': '....',
                               'I': '..', 'J': '.---', 'K': '-.-',
                               'L': '.-..', 'M': '--', 'N': '-.',
                               'O': '---', 'P': '.--.', 'Q': '--.-',
                               'R': '.-.', 'S': '...', 'T': '-',
                               'U': '..-', 'V': '...-', 'W': '.--',
                               'X': '-..-', 'Y': '-.--', 'Z': '--..',
                               '1': '.----', '2': '..---', '3': '...--',
                               '4': '....-', '5': '.....', '6': '-....',
                               '7': '--...', '8': '---..', '9': '----.',
                               '0': '-----', ', ': '--..--', '.': '.-.-.-',
                               '?': '..--..', '/': '-..-.', '-': '-....-', '+': '.-.-.',
                               '(': '-.--.', ')': '-.--.-', '\n': '\n', "'": '.----.'}

            # Function to encrypt the string
            # according to the morse code chart
            def encrypt(mess):
                cipher = ''
                for letter in mess:
                    if letter != ' ':

                        # Looks up the dictionary and adds the
                        # correspponding morse code
                        # along with a space to separate
                        # morse codes for different characters
                        cipher += MORSE_CODE_DICT[letter] + ' '
                    else:
                        # 1 space indicates different characters
                        # and 2 indicates different words
                        cipher += ' '

                return cipher

            # Function to decrypt the string
            # from morse to english
            def decrypt(mess):
                # extra space added at the end to access the
                # last morse code
                global i
                mess += ' '

                decipher = ''
                citext = ''
                for letter in mess:

                    # checks for space
                    if letter != ' ':

                        # counter to keep track of space
                        i = 0

                        # storing morse code of a single character
                        citext += letter

                    # in case of space
                    else:
                        # if i = 1 that indicates a new character
                        i += 1

                        # if i = 2 that indicates a new word
                        if i == 2:

                            # adding space to separate words
                            decipher += ' '
                        else:

                            # accessing the keys using their values (reverse of encryption)
                            decipher += list(MORSE_CODE_DICT.keys())[list(MORSE_CODE_DICT
                                                                          .values()).index(citext)]
                            citext = ''

                return decipher

            if mode == 'de' or mode == 'decrypt':
                await ctx.send(f'```{decrypt(m)}```')
                await ctx.message.add_reaction('<a:tick:821101133849952256>')

            if mode == 'en' or mode == 'encrypt':
                await ctx.send(f'```{encrypt(m)}```')
                await ctx.message.add_reaction('<a:tick:821101133849952256>')

        except ValueError as v:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{v}``` at `{datetime.datetime.utcnow()}`')

        else:
            raise Exception

    @ morsecode.error
    async def morsecode_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-m en never gonna give u up`\n`a-m de -. . ...- . .-.  --. --- -. -. .-  --. .. ...- .  ..-  ..- .--.`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-m en never gonna give u up`\n`a-m de -. . ...- . .-.  --. --- -. -. .-  --. .. ...- .  ..-  ..- .--.`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=["en", "eng"], help="Enigma Machine simulator")
    async def enigma(self, ctx,     alpha: int, beta: int, gama: int, *, input):

        # for debugging u can right click enigma and uncomment print functions
        Enigma = enigma.enigma(
            {"b": 'a', ' ': ' ', 'e': 'z'}, alpha=alpha, beta=beta, gama=gama)

        embed1 = nextcord.Embed(
            title="Enigma Machine", description=f"```{Enigma.encrypt_text(input)}```\n[Click here for more info](https://www.youtube.com/watch?v=a3Z7zEc7AXQ)", color=0x122C34)
        embed1.set_thumbnail(
            url="https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fschooladvisor.my%2Fadmin%2Fuploads%2Fimages%2FNewsbanners%2F9697%2F5ab49e8233b66.jpg&f=1&nofb=1")
        await ctx.send(embed=embed1)

        # dm the settings
        embed2 = nextcord.Embed(
            title="Settings", description=f"[From Message](https://nextcord.com/channels/{ctx.guild.id}/{ctx.channel.id}/{ctx.message.id})\n`x-enigma {alpha} {beta} {gama} <input>`", color=0x122C34)
        embed2.add_field(
            name="Rotors", value=f"Alpha: {alpha}\nBeta: {beta}\nGama: {gama}", inline=True)
        await ctx.author.send(embed=embed2)

    @enigma.error
    async def enigma_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-e 1 2 3 never gonna give u up`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-e 1 2 3 never gonna give u up`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(
                description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-e 1 2 3 never gonna give u up`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['rf'], help='Sends a random useless fact')
    async def randfact(self, ctx):
        url = "https://uselessfacts.jsph.pl/random.json?language=en"

        async with request("GET", url, headers={}) as response:
            if response.status == 200:
                data = await response.json()
                embed = nextcord.Embed(title='Useless Fact', description=f'```{data["text"]}```',
                                       color=0xCBB2FE)
                embed.set_footer(
                    text=f'Requested by:{ctx.author.name}', icon_url=ctx.author.avatar_url)
                await ctx.send(embed=embed)

    @commands.command(aliases=["sf"], help='Set a channel for fact of the day(fotd) where a fact will be sent everyday')
    @commands.has_permissions(manage_channels=True)
    async def setfotd(self, ctx):
        c = 'fotd'
        overwrites = {
            ctx.guild.default_role: nextcord.PermissionOverwrite(
                send_messages=False, read_message_history=True)

        }
        await ctx.guild.create_text_channel(c, overwrites=overwrites)
        await ctx.author.send(f'A new channel called {c} has been created.')

    @setfotd.error
    async def setfotd_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send(f'Oof {ctx.author.mention}, you need manage_channels perms to use this command')
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=["sup", "hi", "hello"], help=' 😎 Special message for the owner')
    @commands.is_owner()
    async def hey(self, ctx):
        await ctx.send(f'Hey ma man thanks for creating me {ctx.author.name} <a:glowinfrog:767402345557393449>')

    @hey.error
    async def hey_error(self, ctx, error):

        if isinstance(error, commands.NotOwner) and ctx.author.id == 772830115532898304:
            await ctx.send("Ello risbaba:D")
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
        elif isinstance(error, commands.NotOwner) and ctx.author.id == 733746318547222638:
            await ctx.send("http://bestanimations.com/Earth&Space/Earth/earth-spinning-rotating-animation-31.gif")
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
        elif isinstance(error, commands.NotOwner) and ctx.author.id == 842093573935202305:
            await ctx.message.add_reaction("<:lmao:841748507361673296>")
            await ctx.message.add_reaction("<:th3:841748509589635102>")
            await ctx.message.add_reaction("<:th:841748509697900544>")
            await ctx.message.add_reaction("<:th2:841748509950083115>")
            await ctx.message.add_reaction("<:th1:841748511540510741>")
            await ctx.message.add_reaction("<:graphic:841748512010010645>")
            await ctx.message.add_reaction("<:th4:841748512244498432>")
            await ctx.message.add_reaction("<:niveadose1959:841748513209188412>")
            await ctx.message.add_reaction("<:th:841748617123594290>")
            await ctx.send(
                'https://media.nextcordapp.net/attachments/812478997207187526/841743637954953266/Nivea_logo.png')
            await ctx.send(
                'https://images-ext-1.nextcordapp.net/external/NhWpYwJ9wJWVNr-fca28I7qeQDWEaJtf0FSLnztH2ak/%3Fid%3DOIP.U4asANztH-3WPeTJzG6KeQHaFj%26pid%3DApi%26P%3D0%26w%3D205%26h%3D155/https/tse4.mm.bing.net/th')
            await ctx.send('https://media.nextcordapp.net/attachments/812478997207187526/841743851671912458/th.png')
            await ctx.send('https://media.nextcordapp.net/attachments/812478997207187526/841744008094941245/th.png')
            await ctx.send(
                'https://media.nextcordapp.net/attachments/812478997207187526/841744322310963200/9db60d269d588562182e864bd420321b.png?width=521&height=396')
            await ctx.send('https://media.nextcordapp.net/attachments/812478997207187526/841744465299636254/th.png')
            await ctx.send('https://media.nextcordapp.net/attachments/812478997207187526/841744524896501780/th.png')
        elif isinstance(error, commands.NotOwner) and ctx.guild.id == 808583740234137610:
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
            for i in ctx.guild.emojis:
                await ctx.message.add_reaction(f"<:{i.name}:{i.id}>")
        elif isinstance(error, commands.NotOwner):
            await ctx.send(
                f"Hey {ctx.author.name}\nWassup I'm {self.bot.user.name}, use the help command to find what i can do!!")
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}```')

    # @commands.command(help='Sets a timer `under maintenance`', hidden=True)
    # async def timer(self, ctx, length: int = None):
    #     a = await ctx.send(f'Set timer for {length} seconds')
    #     await asyncio.sleep(length)
    #     await a.edit(content='Times up!!')

    @commands.command(help='Translates to the lol language of ancient Eygpt')
    async def lol(self, ctx, *, secret):
        global dude
        words = str(secret).split()
        for word in words:
            dude = str(word[1:] + word[0] + "lol")
        embed = nextcord.Embed(title="LOL transalator",
                               description=f'TRANS FROM:\n```{str(secret)}```\n TRANS TO:\n```{dude}```',
                               color=0x122C34)
        await ctx.send(embed=embed)

    @lol.error
    async def lol_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(description=f'Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(description=f'Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(help='F to pay respect')
    async def F(self, ctx):
        F_list = ['`|------------------------------|\n'
                  ' |------------------------------|\n'
                  ' |    |\n'
                  ' |    |\n'
                  ' |    |\n'
                  ' |------------------|\n'
                  ' |------------------|\n'
                  ' |    |\n'
                  ' |    |\n'
                  ' |    |\n'
                  ' |    |\n'
                  '  ---- `\n',
                  'https://emojipedia-us.s3.dualstack.us-west-1.amazonaws.com/thumbs/120/google/274/regional-indicator-symbol-letter-f_1f1eb.png',
                  'https://tse2.mm.bing.net/th?id=OIP.c_6_d5EJgazzPyDJ9ilbUgHaEK&pid=Api&P=0&w=313&h=177',
                  'https://tse2.mm.bing.net/th?id=OIP.-3P2kWWUaApsPz-7tV1enAHaDt&pid=Api&P=0&w=318&h=159',
                  'https://tse1.mm.bing.net/th?id=OIP.581oPYecUe8f1lewZKKgGwHaHa&pid=Api&P=0&w=300&h=300',
                  'https://tse3.mm.bing.net/th?id=OIP.2I91RIfmwKhys4BBTgZ58QHaHa&pid=Api&P=0&w=300&h=300',
                  'https://tse2.mm.bing.net/th?id=OIP.tiUHWO1Yg7o5y0MD085q-AHaEK&pid=Api&P=0&w=279&h=158',
                  'https://media.nextcordapp.net/attachments/850005700091838534/850005718953230376/header.png',
                  'https://media.nextcordapp.net/attachments/850005700091838534/850005969286332447/1634415_1.png?width=432&height=432',
                  'https://images-ext-2.nextcordapp.net/external/auXPfKaUaebQoHupEmEfujJeOhB3sNW4E3fHFEscJCo/https/thumbs2.redgifs.com/OddballLegitimateHusky-size_restricted.gif',
                  'https://images-ext-1.nextcordapp.net/external/rf3rXOKfL_uElzCOyEbyiONemKE_ScMmJztRX-c8XlU/https/forum.treeofsavior.com/uploads/default/original/3X/d/2/d23713cc2c4890ff9dcbc3fb124e445915112b87.gif',
                  'https://images-ext-1.nextcordapp.net/external/ASfnpaxzQdQc_toS0mZRhp_FYEg_wVQzLyLgVlcOw1w/https/i.redd.it/7chplpxr2x311.gif',
                  'https://images-ext-1.nextcordapp.net/external/wlBm4PvSdgLLNmeYDdIdawDUD8iKum5GnzMH9alPl5M/https/media.tenor.com/images/aefc1e63146ffade991aa78acfa92e81/tenor.gif']

        await ctx.send(random.choice(F_list))

    @commands.command(aliases=['akinator', 'aki', 'a'], help='Play the age old akinator game!')
    async def akinatr(self, ctx):
        def check(m):
            return m.author.id == ctx.author.id

        aki = akinator.Akinator()

        q = aki.start_game()

        # try:
        while aki.progression <= 80:

            embed = nextcord.Embed(title=f'{q}', description=f'|`yes`|`no`|`probably`|`probably not`|`idk`|`cancel`|\n[{ctx.author.mention}]',
                                   color=0xFFD35C)
            embed.set_footer(
                text=f'Playin with:{ctx.author.name}', icon_url=ctx.author.avatar_url)
            await ctx.send(embed=embed)

            a = await self.bot.wait_for("message", check=check, timeout=60.0)

            if a.content.lower() == "yes" or a.content.lower() == "y":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "no" or a.content.lower() == "n":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "probably" or a.content.lower() == "p":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "probably not" or a.content.lower() == "pn":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "idk" or a.content.lower() == "i dont know":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "cancel":
                q = aki.answer(a.content.lower())

            elif a.content.lower() == "b":
                try:
                    q = aki.back()
                except akinator.CantGoBackAnyFurther:
                    pass
            else:
                embed = nextcord.Embed(
                    description='Respond with the following pls\n|`yes`|`no`|`probably`|`probably not`|`idk`|`cancel`|',
                    color=nextcord.Colour.orange())
                await ctx.send(embed=embed)

        aki.win()
        embed = nextcord.Embed(title='My Guess:',
                               description=f"```I am {aki.progression}% sure that it is \n\"{aki.first_guess['name']}\"(y/n)```\n**About**:`{aki.first_guess['description']}`",
                               color=nextcord.Colour.teal())
        embed.set_thumbnail(url=f"{aki.first_guess['absolute_picture_path']}")
        embed.set_footer(text='Am I right?(y/n)')
        await ctx.send(embed=embed)

        ok = await self.bot.wait_for("message", check=check)

        if ok.content.lower() == "yes" or ok.content.lower() == "y":
            embed = nextcord.Embed(color=0x7EE081)
            embed.set_image(
                url='http://s3.mirror.co.uk/mirror/ampp3d/articles/game_over_glow.gif')
            embed.set_footer(text="GG it was gr8 playin with u:)")
            await ctx.send(embed=embed)
        elif ok.content.lower() == "no" or ok.content.lower() == "n":
            embed = nextcord.Embed(color=0xCD523C)
            embed.set_image(
                url='http://s3.mirror.co.uk/mirror/ampp3d/articles/game_over_glow.gif')
            embed.set_footer(text='GG imma beat u nxt time:)')
            await ctx.send(embed=embed)

    @akinatr.error
    async def akinatr_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(title='GAME ENDED', color=0xCD523C)
            embed.set_footer(
                text="This is probably coz the user didn\'t respond for a while or typed cancel")
            embed.set_thumbnail(
                url='https://thebluefacade.files.wordpress.com/2016/12/mzw9z.gif')
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    # @commands.command(aliases=["gi"], help="Search Engine for GIFS")
    # async def giphy(self, ctx, *, q):
    #     api_key = GIF
    #     api_instance = giphy_client.DefaultApi()
    #     try:
    #         api_responce = api_instance.gifs_search_get(api_key, q, limit=5, rating='pg')
    #         lst = list(api_responce.data)
    #         giff = random.choice(lst)
    #         await ctx.send(giff.embed_url)
    #     except ApiException as e:
    #         channel = self.bot.get_channel(822157424303407114)
    #         await channel.send(f'```{e}``` at `{datetime.datetime.utcnow()}`')
    #     except IndexError as e:
    #         embed = nextcord.Embed(description='No GIF found.',
    #                               color=nextcord.Colour.blurple())
    #         embed.set_image(url='https://media.tenor.com/images/a5164274744f647b97486a9b8b8cd66b/tenor.gif')
    #         embed.set_footer(text='Powered By Giphy')
    #         await ctx.send(embed=embed)

    # @giphy.error
    # async def giphy_error(self, ctx, error):
    #     if isinstance(error, commands.MissingRequiredArgument):
    #         embed = nextcord.Embed(description='Pls provide an input for <query>\n Ex: `x-giphy hello`',
    #                               color=0xCD523C)
    #         await ctx.send(embed=embed)
    #     elif isinstance(error, commands.BadArgument):
    #         embed = nextcord.Embed(description='Pls provide an input for <query>\n Ex: `x-giphy hello`',
    #                               color=0xCD523C)
    #         await ctx.send(embed=embed)

    # @commands.command(aliases=['gi'], help='GIF search engine (Powered by Tenor)')
    # async def gif(self, ctx, *, search):
    #     api_instance = giphy_client.DefaultApi()
    #     api_key = GIF  # str | Giphy API Key.
    #     q = search  # str | Search query term or prhase.
    #     # int | The maximum number of records to return. (optional) (default to 25)
    #     limit = 25
    #     # int | An optional results offset. Defaults to 0. (optional) (default to 0)
    #     offset = 0
    #     rating = 'g'  # str | Filters results by specified rating. (optional)
    #     # str | Specify default country for regional content; use a 2-letter ISO 639-1 country code. See list of supported languages <a href = \"../language-support\">here</a>. (optional)
    #     lang = 'en'
    #     # str | Used to indicate the expected response format. Default is Json. (optional) (default to json)
    #     fmt = 'json'

    #     try:
    #         # Search Endpoint
    #         api_response = api_instance.gifs_search_get(
    #             api_key, q, limit=limit, offset=offset, rating=rating, lang=lang, fmt=fmt)
    #         print("sus")
    #         print(api_response)
    #         await ctx.send(api_response["data"][0])

    #     except ApiException as e:
    #         print("Exception when calling DefaultApi->gifs_search_get: %s\n" % e)

    @commands.command(aliases=['gi'], help='GIF search engine (Powered by Tenor)')
    async def gif(self, ctx, *, search):
        apikey = GIF
        lmt = 3

        r = requests.get(
            "https://g.tenor.com/v1/search?q=%s&key=%s&limit=%s" % (search, apikey, lmt))

        if r.status_code == 200:
            top_gif = json.loads(r.content)
            await ctx.send(top_gif["results"][0]["media"][0]["tinygif"]["url"])

        else:
            print('A problem accored')

    @gif.error
    async def gif_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(description='Pls provide an input for <query>\n Ex: `x-gif hello`',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(description='Pls provide an input for <query>\n Ex: `x-gif hello`',
                                   color=0xCD523C)
            await ctx.send(embed=embed)


def setup(bot):
    bot.add_cog(Fun(bot))
