# here u write the code made for fun
from sqlite3.dbapi2 import OperationalError
import nextcord
from nextcord.ext import commands, tasks, menus
from datetime import datetime
from aiohttp import request
import random
import akinator
import datetime
from nextcord.ext.commands.core import has_permissions
import requests
import json
import os
from dotenv import load_dotenv
import giphy_client
from giphy_client.rest import ApiException
import asyncio
import sqlite3
import itertools
import ast

load_dotenv()
WOLF = os.getenv("wolf_api")
GIF = os.getenv("gif_api")
CATAPI = os.getenv("catapi")

# setting up buttons


# Class for the Cat list Pagination
class CustomButtonMenuPages(menus.ButtonMenuPages, inherit_buttons=False):
    """
    This class overrides the default ButtonMenuPages without inheriting the buttons
    by setting inherit_buttons to False.
    This allows us to add our own buttons with custom labels, styles, or even callbacks.
    """

    def __init__(self, source, timeout=60):
        super().__init__(source, timeout=timeout)

        # You can change the buttons to have custom labels and styles by setting
        # inherit_buttons=False above and adding them with self.add_item as shown below.
        # Note: None of the buttons are required you can leave any of them out
        self.add_item(menus.MenuPaginationButton(emoji=self.FIRST_PAGE))
        self.add_item(menus.MenuPaginationButton(emoji=self.PREVIOUS_PAGE))
        self.add_item(menus.MenuPaginationButton(emoji=self.NEXT_PAGE))
        self.add_item(menus.MenuPaginationButton(emoji=self.LAST_PAGE))

        # Rearrange the buttons (place the Stop button (first button) at the end of the list)
        self.children = self.children[1:] + self.children[:1]

        # Disable buttons that are unavailable to be pressed at the start
        self._disable_unavailable_buttons()

    # To change the callback function, we can use the button decorator
    @nextcord.ui.button(emoji="\N{BLACK SQUARE FOR STOP}")
    async def stop_button(self, button, interaction):
        await interaction.response.send_message("You pressed stop.", ephemeral=True)
        self.stop()


class MyCatList(menus.ListPageSource):
    def __init__(self, data):
        super().__init__(data, per_page=10)

    async def format_page(self, menu, entries):
        offset = menu.current_page * self.per_page
        embed = nextcord.Embed(
            title="Cat List",
            description="\n".join(
                f"{int(i + 1)}. {v}" for i, v in enumerate(entries, start=offset)
            ),
            colour=0xFFD35C,
        )
        embed.set_footer(
            text=f"Page {menu.current_page + 1}/{self.get_max_pages()}")
        return embed


# class for the fun cog


class Fun(commands.Cog, name="fun"):
    """
    Just some random commands to have fun with
    """

    cog_emoji = "🎉"

    def __init__(self, bot):
        self.bot = bot

    # tasks
    random_time = random.randint(2, 6)

    @tasks.loop(hours=random_time)
    async def cat_game(self):
        print("hello there")

    # events

    @commands.Cog.listener()
    async def on_ready(self):
        self.cat_game.start()
        print("[BOT]|ONLINE|  FUN |READY")

    # baground tasks
    # Cat Game
    @tasks.loop(hours=1)
    async def cat_game(self):
        guild = self.bot.get_guild(806436895122260011)
        rand_channel_gen = random.choice(guild.text_channels)
        conn = sqlite3.connect("moibot.db")
        c = conn.cursor()
        api_key = CATAPI
        headers = {"x-api-key": api_key}
        r = requests.get(
            "https://api.thecatapi.com/v1/breeds", headers=headers)
        # embed = nextcord.Embed(color=0xFFD35C)
        # embed.set_image(
        #     url="https://media.discordapp.net/attachments/908734776406581270/910049976019726396/download.gif"
        # )
        # embed.set_footer(text="Loading Game...")

        await asyncio.sleep(2)
        if r.status_code == 200:
            # gets the cat from the api
            cats = json.loads(r.content)
            # random cat is selected
            # num_gen = random.randint(0, 66)
            num_gen = random.choice([0, 66])
            # num_gen = 66 #for testing only
            rand_num = num_gen
            random_cat = cats[rand_num]["image"]["url"]
            embed2 = nextcord.Embed(
                title="Name the breed to catch it!!", color=0xFFD35C)
            # random cat is sent
            embed2.set_image(url=random_cat)
            embed2.set_footer(text="Powered by TheCatApi")
            msg2 = await rand_channel_gen.send(embed=embed2)

            # to get the name of the cat and check
            random_cat_name = cats[rand_num]["name"]
            try:
                def check(m):
                    return m.channel.id == rand_channel_gen.id
                cat_check = await self.bot.wait_for("message", check=check, timeout=30)
            except asyncio.TimeoutError:
                embed = nextcord.Embed(
                    title="You took to long!!! Better luck nxt time", color=0xCD523C
                )
                await msg2.edit(embed=embed)
            else:
                if cat_check.content.lower() == random_cat_name.lower():

                    c.execute(
                        f'SELECT userid FROM cat_game_data WHERE userid="{cat_check.author.id}"'
                    )
                    user_exists = c.fetchone()

                    # Gets the list of cats
                    c.execute(
                        f"SELECT cats_owned FROM cat_game_data WHERE userid = {cat_check.author.id}"
                    )
                    cat_exists = c.fetchone()
                    # Gets the total points for the cats
                    c.execute(
                        f"SELECT points FROM cat_game_data WHERE userid = {cat_check.author.id}"
                    )
                    cat_points = c.fetchone()

                    # # the sqlite3 output is a tuple in list here it is conv to just list
                    # list_conv = (
                    #     list(itertools.chain(cat_exists))
                    #     if cat_exists is not None
                    #     else None
                    # )
                    all_cats = ast.literal_eval(*cat_exists)
                    # The logic
                    if cat_exists is None or random_cat_name not in all_cats:
                        if user_exists is None:
                            # Creates a list of cats
                            total_cats = []
                            total_cats.append(random_cat_name)
                            data = f"INSERT INTO cat_game_data(user, userid, serverid, cats_owned, points) VALUES(?,?,?,?,?)"
                            val = (
                                str(cat_check.author),
                                int(cat_check.author.id),
                                int(cat_check.guild.id),
                                str(total_cats),
                                int(rand_num + 10),
                            )
                            c.execute(data, val)

                            embed = nextcord.Embed(
                                title="Your very first CATCH!!",
                                description=f"Points:{rand_num + 10} {cat_check.author.mention} caught {random_cat_name}",
                                color=0x7EE081,
                            )
                            await msg2.edit(embed=embed)
                        elif user_exists is not None:
                            all_cats = ast.literal_eval(*cat_exists)

                            all_cats.append(random_cat_name)
                            # converting a tuple to integer
                            int_conv = int("".join(map(str, cat_points)))
                            data = "UPDATE cat_game_data SET cats_owned = ?, points = ? WHERE userid = ?"
                            val = (
                                str(all_cats),
                                int(int_conv + rand_num + 10),
                                int(cat_check.author.id),
                            )
                            c.execute(data, val)

                            embed = nextcord.Embed(
                                title="Ayyy!",
                                description=f"Points:{rand_num + 10} {cat_check.author.mention} caught {random_cat_name}",
                                color=0x7EE081,
                            )
                            await msg2.edit(embed=embed)
                    elif random_cat_name in all_cats:
                        embed = nextcord.Embed(
                            title="Hey you cant do that!!!",
                            description="You already have this cat in ur inventory",
                            color=0xCD523C,
                        )
                        embed.set_image(
                            url="https://media.tenor.com/images/6443ea0ff16d4d82d6c66596c118ebe5/tenor.gif"
                        )
                        await msg2.edit(embed=embed)

                    conn.commit()
                else:
                    embed = nextcord.Embed(
                        title="Yikes!!! you failed to catch it", color=0xCD523C
                    )
                    await rand_channel_gen.send(embed=embed)

        conn.close()

    # commands
    @commands.command(help="Sends a RIP ascii art")
    async def rip(self, ctx, member: nextcord.Member = None):
        if member is None:
            await ctx.send(
                "```                                  \n"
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
                "      _.%%%%%%@@@@@@%%_/%\_%@@%%@@@@@@@%%%%%%\n```"
            )
        else:
            await ctx.send(
                "```                                  \n"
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
                "      _.%%%%%%@@@@@@%%_/%\_%@@%%@@@@@@@%%%%%%\n```"
            )

    @commands.command(aliases=["rf"], help="Sends a random useless fact")
    async def randfact(self, ctx):
        url = "https://uselessfacts.jsph.pl/random.json?language=en"

        async with request("GET", url, headers={}) as response:
            if response.status == 200:
                data = await response.json()
                embed = nextcord.Embed(
                    title="Useless Fact",
                    description=f'```{data["text"]}```',
                    color=0xCBB2FE,
                )
                embed.set_footer(
                    text=f"Requested by:{ctx.author.name}", icon_url=ctx.author.avatar
                )
                await ctx.send(embed=embed)

    @commands.command(
        aliases=["sf"],
        help="Set a channel for fact of the day(fotd) where a fact will be sent everyday",
    )
    @commands.has_permissions(manage_channels=True)
    async def setfotd(self, ctx):
        c = "fotd"
        overwrites = {
            ctx.guild.default_role: nextcord.PermissionOverwrite(
                send_messages=False, read_message_history=True
            )
        }
        await ctx.guild.create_text_channel(c, overwrites=overwrites)
        await ctx.author.send(f"A new channel called {c} has been created.")

    @setfotd.error
    async def setfotd_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send(
                f"Oof {ctx.author.mention}, you need manage_channels perms to use this command"
            )
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f"```{error}``` at `{datetime.datetime.utcnow()}`")

    @commands.command(
        aliases=["sup", "hi", "hello"], help=" 😎 Special message for the owner"
    )
    @commands.is_owner()
    async def hey(self, ctx):
        await ctx.send(
            f"Hey ma man thanks for creating me {ctx.author.name} <a:glowinfrog:767402345557393449>"
        )

    @hey.error
    async def hey_error(self, ctx, error):

        if isinstance(error, commands.NotOwner) and ctx.author.id == 772830115532898304:
            await ctx.send("Ello risbaba:D")
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
        elif (
            isinstance(
                error, commands.NotOwner) and ctx.author.id == 733746318547222638
        ):
            await ctx.send(
                "Happy Bday:D\nhttp://bestanimations.com/Earth&Space/Earth/earth-spinning-rotating-animation-31.gif"
            )
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
        elif (
            isinstance(
                error, commands.NotOwner) and ctx.author.id == 842093573935202305
        ):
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
                "https://media.discordapp.net/attachments/812478997207187526/841743637954953266/Nivea_logo.png"
            )
            await ctx.send(
                "https://images-ext-1.discordapp.net/external/NhWpYwJ9wJWVNr-fca28I7qeQDWEaJtf0FSLnztH2ak/%3Fid%3DOIP.U4asANztH-3WPeTJzG6KeQHaFj%26pid%3DApi%26P%3D0%26w%3D205%26h%3D155/https/tse4.mm.bing.net/th"
            )
            await ctx.send(
                "https://media.discordapp.net/attachments/812478997207187526/841743851671912458/th.png"
            )
            await ctx.send(
                "https://media.discordapp.net/attachments/812478997207187526/841744008094941245/th.png"
            )
            await ctx.send(
                "https://media.discordapp.net/attachments/812478997207187526/841744322310963200/9db60d269d588562182e864bd420321b.png?width=521&height=396"
            )
            await ctx.send(
                "https://media.discordapp.net/attachments/812478997207187526/841744465299636254/th.png"
            )
            await ctx.send(
                "https://media.discordapp.net/attachments/812478997207187526/841744524896501780/th.png"
            )
        elif (
            isinstance(
                error, commands.NotOwner) and ctx.guild.id == 808583740234137610
        ):
            await ctx.message.add_reaction("<a:dab:841727166031200266>")
            for i in ctx.guild.emojis:
                await ctx.message.add_reaction(f"<:{i.name}:{i.id}>")
        elif isinstance(error, commands.NotOwner):
            await ctx.send(
                f"Hey {ctx.author.name}\nWassup I'm {self.bot.user.name}, use the help command to find what i can do!!"
            )
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f"```{error}```")

    # @commands.command(help='Sets a timer `under maintenance`', hidden=True)
    # async def timer(self, ctx, length: int = None):
    #     a = await ctx.send(f'Set timer for {length} seconds')
    #     await asyncio.sleep(length)
    #     await a.edit(content='Times up!!')

    @commands.command(help="Translates to the lol language of ancient Eygpt")
    async def lol(self, ctx, *, secret):
        global dude
        words = str(secret).split()
        for word in words:
            dude = str(word[1:] + word[0] + "lol")
        embed = nextcord.Embed(
            title="LOL transalator",
            description=f"TRANS FROM:\n```{str(secret)}```\n TRANS TO:\n```{dude}```",
            color=0x122C34,
        )
        await ctx.send(embed=embed)

    @lol.error
    async def lol_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(
                description=f"Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f"Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description=f"Pls provide an input for {ctx.command.signature}\n Ex:\n`x-lol bruh`",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f"```{error}``` at `{datetime.datetime.utcnow()}`")

    @commands.command(help="F to pay respect")
    async def F(self, ctx):
        F_list = [
            "`|------------------------------|\n"
            " |------------------------------|\n"
            " |    |\n"
            " |    |\n"
            " |    |\n"
            " |------------------|\n"
            " |------------------|\n"
            " |    |\n"
            " |    |\n"
            " |    |\n"
            " |    |\n"
            "  ---- `\n",
            "https://emojipedia-us.s3.dualstack.us-west-1.amazonaws.com/thumbs/120/google/274/regional-indicator-symbol-letter-f_1f1eb.png",
            "https://tse2.mm.bing.net/th?id=OIP.c_6_d5EJgazzPyDJ9ilbUgHaEK&pid=Api&P=0&w=313&h=177",
            "https://tse2.mm.bing.net/th?id=OIP.-3P2kWWUaApsPz-7tV1enAHaDt&pid=Api&P=0&w=318&h=159",
            "https://tse1.mm.bing.net/th?id=OIP.581oPYecUe8f1lewZKKgGwHaHa&pid=Api&P=0&w=300&h=300",
            "https://tse3.mm.bing.net/th?id=OIP.2I91RIfmwKhys4BBTgZ58QHaHa&pid=Api&P=0&w=300&h=300",
            "https://tse2.mm.bing.net/th?id=OIP.tiUHWO1Yg7o5y0MD085q-AHaEK&pid=Api&P=0&w=279&h=158",
            "https://media.discordapp.net/attachments/850005700091838534/850005718953230376/header.png",
            "https://media.discordapp.net/attachments/850005700091838534/850005969286332447/1634415_1.png?width=432&height=432",
            "https://images-ext-2.discordapp.net/external/auXPfKaUaebQoHupEmEfujJeOhB3sNW4E3fHFEscJCo/https/thumbs2.redgifs.com/OddballLegitimateHusky-size_restricted.gif",
            "https://images-ext-1.discordapp.net/external/rf3rXOKfL_uElzCOyEbyiONemKE_ScMmJztRX-c8XlU/https/forum.treeofsavior.com/uploads/default/original/3X/d/2/d23713cc2c4890ff9dcbc3fb124e445915112b87.gif",
            "https://images-ext-1.discordapp.net/external/ASfnpaxzQdQc_toS0mZRhp_FYEg_wVQzLyLgVlcOw1w/https/i.redd.it/7chplpxr2x311.gif",
            "https://images-ext-1.discordapp.net/external/wlBm4PvSdgLLNmeYDdIdawDUD8iKum5GnzMH9alPl5M/https/media.tenor.com/images/aefc1e63146ffade991aa78acfa92e81/tenor.gif",
        ]

        await ctx.send(random.choice(F_list))

    @commands.command(
        aliases=["akinator", "aki", "a"], help="Play the age old akinator game!"
    )
    async def akinatr(self, ctx):
        def check(m):
            return m.author.id == ctx.author.id

        aki = akinator.Akinator()

        q = aki.start_game()

        # try:
        while aki.progression <= 80:

            embed = nextcord.Embed(
                title=f"{q}",
                description=f"|`yes`|`no`|`probably`|`probably not`|`idk`|`cancel`|\n[{ctx.author.mention}]",
                color=0xFFD35C,
            )
            embed.set_footer(
                text=f"Playin with:{ctx.author.name}", icon_url=ctx.author.avatar
            )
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
                    description="Respond with the following pls\n|`yes`|`no`|`probably`|`probably not`|`idk`|`cancel`|",
                    color=nextcord.Colour.orange(),
                )
                await ctx.send(embed=embed)

        aki.win()
        embed = nextcord.Embed(
            title="My Guess:",
            description=f"```I am {aki.progression}% sure that it is \n\"{aki.first_guess['name']}\"(y/n)```\n**About**:`{aki.first_guess['description']}`",
            color=nextcord.Colour.teal(),
        )
        embed.set_thumbnail(url=f"{aki.first_guess['absolute_picture_path']}")
        embed.set_footer(text="Am I right?(y/n)")
        await ctx.send(embed=embed)

        ok = await self.bot.wait_for("message", check=check)

        if ok.content.lower() == "yes" or ok.content.lower() == "y":
            embed = nextcord.Embed(color=0x7EE081)
            embed.set_image(
                url="http://s3.mirror.co.uk/mirror/ampp3d/articles/game_over_glow.gif"
            )
            embed.set_footer(text="GG it was gr8 playin with u:)")
            await ctx.send(embed=embed)
        elif ok.content.lower() == "no" or ok.content.lower() == "n":
            embed = nextcord.Embed(color=0xCD523C)
            embed.set_image(
                url="http://s3.mirror.co.uk/mirror/ampp3d/articles/game_over_glow.gif"
            )
            embed.set_footer(text="GG imma beat u nxt time:)")
            await ctx.send(embed=embed)

    @akinatr.error
    async def akinatr_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(title="GAME ENDED", color=0xCD523C)
            embed.set_footer(
                text="This is probably coz the user didn't respond for a while or typed cancel"
            )
            embed.set_thumbnail(
                url="https://thebluefacade.files.wordpress.com/2016/12/mzw9z.gif"
            )
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f"```{error}``` at `{datetime.datetime.utcnow()}`")

    @commands.command(aliases=["gi"], help="GIF search engine (Powered by Tenor)")
    async def gif(self, ctx, *, search):
        apikey = GIF
        lmt = 3

        r = requests.get(
            "https://g.tenor.com/v1/search?q=%s&key=%s&limit=%s" % (
                search, apikey, lmt)
        )

        if r.status_code == 200:
            top_gif = json.loads(r.content)
            await ctx.send(top_gif["results"][0]["media"][0]["tinygif"]["url"])

        else:
            print("A problem accored")

    @gif.error
    async def gif_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description="Pls provide an input for <query>\n Ex: `x-gif hello`",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)
        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description="Pls provide an input for <query>\n Ex: `x-gif hello`",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)

    @commands.group(help="A cat minigame", invoke_without_command=True)
    async def cat(self, ctx):
        await ctx.reply(
            "This game is still under Beta testing use `a-help cat` for more info\n `a-suggest <suggestion>` if u find a bug"
        )

    # @cat.error()
    # async def cat_error(self, ctx, error):
    #     channel = self.bot.get_channel(822157424303407114)
    #     await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @cat.command(help="Adds the cat minigame to your server(Doesnt wrk atm)")
    @commands.has_permissions(administrator=True)
    async def add(self, ctx):
        conn = sqlite3.connect()
        c = conn.cursor()
        c.execute(
            f"""
        SELECT userid FROM cat_game_data WHERE serverid = {ctx.guild.id}
        """
        )
        get_server = c.fetchone()
        if get_server is None:
            data = """
            INSERT INTO cat_game_data(user, userid, serverid) VALUES(?, ?, ?, ?)
            """
            val = (str(ctx.author), str(ctx.author.id), str(ctx.guild.id))
            c.execute(data, val)
        elif get_server is not None:
            embed = nextcord.Embed(
                title="This Server Exists",
                description=f"{ctx.author.mention} this server was previously added by another user and the game wrks!!",
                color=0xCD523C,
            )
            await ctx.send(embed=embed)

    # @cat.command()
    # async def remove(self, ctx):

    @cat.command(aliases=["inv"], help="To check ur Cat Inventory")
    async def inventory(self, ctx):
        conn = sqlite3.connect("moibot.db")
        c = conn.cursor()
        c.execute(
            f"""
        SELECT cats_owned FROM cat_game_data WHERE userid = {ctx.author.id}
        """
        )
        cats = c.fetchone()
        # the sqlite3       output is a tuple in list here it is conv to just list
        list_conv = list(itertools.chain(*cats))
        # the final cat list
        cats_inv = []
        for i in list_conv:
            if i == None:
                pass
            else:
                cats_inv.append(i)
        # a shorthand if statement for how much more is there in the list
        cats_left = f"... (+{len(cats_inv) - 4})" if len(cats_inv) > 4 else "."
        embed = nextcord.Embed(
            title="Inventory", description=f"of: {ctx.author.mention}", color=0xFFD35C
        )

        embed.add_field(
            name="Cats Owned", value=f"{cats_inv[0:4]}{cats_left}", inline=True
        )
        embed.add_field(name="Total Number", value=len(cats_inv))
        await ctx.send(embed=embed)

    # @cat.command(help="To Try out the game(this will soon be automated)")
    # async def game(self, ctx):
    #     conn = sqlite3.connect("moibot.db")
    #     c = conn.cursor()

    #     api_key = CATAPI
    #     headers = {"x-api-key": api_key}
    #     r = requests.get(
    #         "https://api.thecatapi.com/v1/breeds", headers=headers)
    #     embed = nextcord.Embed(color=0xFFD35C)
    #     embed.set_image(
    #         url="https://media.discordapp.net/attachments/908734776406581270/910049976019726396/download.gif"
    #     )
    #     embed.set_footer(text="Loading Game...")
    #     msg = await ctx.send(embed=embed)
    #     await asyncio.sleep(2)
    #     if r.status_code == 200:
    #         # gets the cat from the api
    #         cats = json.loads(r.content)
    #         # random cat is selected
    #         num_gen = random.randint(0, 66)
    #         # num_gen = 66 #for testing only
    #         rand_num = num_gen
    #         random_cat = cats[rand_num]["image"]["url"]
    #         embed2 = nextcord.Embed(
    #             title="Name the breed to catch it!!", color=0xFFD35C
    #         )
    #         # random cat is sent
    #         embed2.set_image(url=random_cat)
    #         embed2.set_footer(text="Powered by TheCatApi")
    #         msg2 = await msg.edit(embed=embed2)

    #         # to get the name of the cat and check
    #         random_cat_name = cats[rand_num]["name"]
    #         try:
    #             cat_check = await self.bot.wait_for("message", timeout=30)
    #         except asyncio.TimeoutError:
    #             embed = nextcord.Embed(
    #                 title="You took to long!!! Better luck nxt time", color=0xCD523C
    #             )
    #             await msg2.edit(embed=embed)
    #         else:
    #             if cat_check.content.lower() == random_cat_name.lower():
    #                 try:
    #                     # c.execute(
    #                     #     f"PRAGMA table_info ('cat_game')")

    #                     c.execute(
    #                         f'SELECT "{cat_check.author.id}" FROM cat_game WHERE "{cat_check.author.id}"="{random_cat_name}"'
    #                     )
    #                     cat_exists = c.fetchone()
    #                     if cat_exists is None:
    #                         data = f'UPDATE cat_game SET "{cat_check.author.id}" = ? WHERE cat_id = {rand_num + 1} '
    #                         val = (random_cat_name,)
    #                         c.execute(data, val)
    #                         embed = nextcord.Embed(
    #                             title="Ayyy!",
    #                             description=f"{cat_check.author.mention} caught {random_cat_name}",
    #                             color=0x7EE081,
    #                         )
    #                         await msg2.edit(embed=embed)
    #                     elif cat_exists is not None:
    #                         embed = nextcord.Embed(
    #                             title="Hey you cant do that!!!",
    #                             description="You already have this cat in ur inventory",
    #                             color=0xCD523C,
    #                         )
    #                         embed.set_image(
    #                             url="https://media.tenor.com/images/6443ea0ff16d4d82d6c66596c118ebe5/tenor.gif"
    #                         )
    #                         await msg2.edit(embed=embed)

    #                 except OperationalError:
    #                     print("opercational error")
    #                     c.execute(
    #                         # f"ALTER TABLE cat_game ADD COLUMN {cat_check.author.id}")
    #                         f'ALTER TABLE cat_game ADD COLUMN "{cat_check.author.id}" TEXT'
    #                     )
    #                     await asyncio.sleep(1)
    #                     # in data the cat value is added and since list starts with 0 the id is added by 1 to get it right
    #                     data = f"""
    #                             INSERT INTO cat_game("{cat_check.author.id}")
    #                             VALUES(?)
    #                             """
    #                     val = (str(random_cat_name),)
    #                     c.execute(data, val)

    #                     embed = nextcord.Embed(
    #                         title="Ayyy!",
    #                         description=f"{cat_check.author.mention} caught {random_cat_name}",
    #                         color=0x7EE081,
    #                     )
    #                     await msg2.edit(embed=embed)

    #                 # # if their id is a column then
    #                 # elif str(cat_check.author.id) not in userid:
    #                 #     c.execute(
    #                 #         f'SELECT "{cat_check.author.id}" FROM cat_game WHERE "{cat_check.author.id}"="{random_cat_name}"')
    #                 #     cat_exists = c.fetchone()
    #                 #     if cat_exists is None:
    #                 #         data = (
    #                 #             f'UPDATE cat_game SET "{cat_check.author.id}" = ?')
    #                 #         val = (random_cat_name,)
    #                 #         c.execute(data, val)
    #                 #         embed = nextcord.Embed(
    #                 #             title="Ayyy!", description=f"{cat_check.author.mention} caught {random_cat_name}", color=0x7EE081)
    #                 #         await msg2.edit(embed=embed)
    #                 #     elif cat_exists is not None:
    #                 #         embed = nextcord.Embed(
    #                 #             title="Hey you cant do that!!!", description="You already have this cat in ur inventory", color=0xCD523C)
    #                 #         embed.set_image(
    #                 #             url="https://media.tenor.com/images/6443ea0ff16d4d82d6c66596c118ebe5/tenor.gif")
    #                 #         await ctx.send(embed=embed)
    #                 conn.commit()
    #             else:
    #                 embed = nextcord.Embed(
    #                     title="Yikes!!! you failed to catch it", color=0xCD523C
    #                 )
    #                 await ctx.send(embed=embed)

    #     # Updating the cat count
    #     conn = sqlite3.connect("moibot.db")
    #     c = conn.cursor()
    #     c.execute(
    #         f"""
    #     SELECT "{ctx.author.id}" FROM cat_game
    #     """
    #     )
    #     cats = c.fetchall()
    #     # the sqlite3 output is a tuple in list here it is conv to just list
    #     list_conv = list(itertools.chain(*cats))
    #     # the final cat list
    #     cats_inv = []
    #     for i in list_conv:
    #         if i == None:
    #             pass
    #         else:
    #             cats_inv.append(i)
    #     conn.close()

    @cat.command(
        name="list", aliases=["li"], help="Learn more about the cat breeds in this game"
    )
    async def cat_list(self, ctx):
        with open("json/catlist.json", "r") as c:
            data = json.load(c)

        cat_list = []

        for i in range(0, 67):
            try:
                cat_list.append(
                    f'[{data[i]["name"]}]({data[i]["wikipedia_url"]})')
            except KeyError:
                cat_list.append(f'{data[i]["name"]}')

        pages = CustomButtonMenuPages(source=MyCatList(cat_list))
        await pages.start(ctx)


def setup(bot):
    bot.add_cog(Fun(bot))
