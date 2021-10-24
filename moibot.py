import sys
import traceback
from itertools import cycle
import discord
from discord.ext import commands, tasks
# from discord_slash import SlashCommand, SlashCommandOptionType, SlashContext
import datetime
import sqlite3
import asyncio
import logging
import os
from dotenv import load_dotenv
import requests
import json

# import typing
"""
COLOR SCHEME:
-info about bot is 0xD5D6D7 {light gray}
-games 0xFFD35C {orange yellow crayola} 
-win/positive 0x7EE081 {Light Green}
-loose/negative 0xCD523C {Cedar Chest}
-translations/verify 0x122C34 {gunmetal}
-cooldown 0xA33B29 {chinese red}
"""
# load .env file
load_dotenv()
TOKEN = os.getenv("dsc_token")
TOKEN2 = os.getenv("dsc_token2")

PREFIX = ['a-', 'A-']


async def get_prefix(bot, message):
    try:
        conn = sqlite3.connect('prefixes.db')
        c = conn.cursor()

        c.execute(
            f"SELECT prefix FROM prefixes WHERE serverid = {message.guild.id}")
        prefix = c.fetchone()

        # print(f'{message.guild.name}, {message.author.name}')
        #
        # if message.guild.id is None:
        #     print('ok')
        #     embed = discord.Embed(description='Sry... but for the bot to work u need to add it to a server')
        #     await message.guild.send(embed=embed)

        if prefix is None:
            return commands.when_mentioned_or(*PREFIX)(bot, message)
        elif prefix is not None:
            PREEFIX = ['a-', 'A-', *prefix]
            return commands.when_mentioned_or(*PREEFIX)(bot, message)

    except AttributeError:
        embed = discord.Embed(
            description='Pls add my bot to a server to use it', color=discord.Colour.blurple())
        embed.set_footer(text="Thank You :)")
        await message.author.send(embed=embed)


logger = logging.getLogger('discord')
logger.setLevel(logging.ERROR)
handler = logging.FileHandler(
    filename='discord.log', encoding='utf-8', mode='w')
handler.setFormatter(logging.Formatter(
    '%(asctime)s:%(levelname)s:%(name)s: %(message)s'))
logger.addHandler(handler)

bot = commands.Bot(command_prefix=get_prefix, intents=discord.Intents.all())

# slash = SlashCommand(bot)  # Declares slash commands through the client.

cog_extentions = ['cogs.main', 'cogs.mod', 'cogs.emoji', 'cogs.cal', 'cogs.fun', 'cogs.help',
                  'cogs.owner', 'cogs.verify', 'cogs.utils', "cogs.verify"]

if __name__ == '__main__':
    # bot.load_extension("jishaku")  # this is for debugging only
    for extension in cog_extentions:
        try:
            bot.load_extension(extension)
        except Exception as e:
            print(f'Failed to load extension {extension}', file=sys.stderr)
            traceback.print_exc()


@bot.event
async def on_ready():
    change_status.start()
    # covid.start()
    print(f'[BOT]|ONLINE|{discord.__version__}')


@bot.event
async def on_message(message):
    await bot.process_commands(message)


# @slash.slash(name="test")
# async def _test(ctx: SlashContext):
#     embed = discord.Embed(title="embed test")
#     await ctx.send(content="test", embeds=[embed])


# @slash.slash(name="bruh")
# async def _bruh(ctx: SlashContext):
#     embed = discord.Embed(title="embed test")
#     await ctx.send(content="test", embeds=[embed])


status = cycle(['with | a-help | a-abt | a-support | a-suggest |',
                'Forgot prefix? type \'a-sp <new_prefix>\'',
                'Need help? Join our server: https://discord.gg/n4ZyjDGmKj'])


@tasks.loop(seconds=5)
async def change_status():
    await bot.change_presence(status=discord.Status.idle, activity=discord.Game(next(status)))


# @tasks.loop(hours=12)
# async def covid():
#     guild = bot.get_guild(752479503506210858)
#     covid = guild.get_channel(848569473811349524)

#     r = requests.get(f'https://www.trackcorona.live/api/countries')
#     text_json = json.loads(r.text)

#     confirmed = []
#     dead = []
#     recovereds = []
#     for number in range(0, 230):
#         confirmed.append(text_json["data"][int(number)]["confirmed"])
#         dead.append(text_json["data"][int(number)]["dead"])
#         recovereds.append(text_json["data"][int(number)]["recovered"])

#     embed = discord.Embed(
#         title=f'The Latest Update on COVID-19, World', description=f"Planet:`Earth`"
#                                                                    f"", color=0xD5D6D7)
#     embed.set_thumbnail(
#         url='https://www.blopeur.com/assets/img/blog/covid.gif')
#     embed.add_field(name="Deaths:", value=f'```{"{:,}".format(sum(dead))}```')
#     embed.add_field(name="Confirmed cases:", value=f'```{"{:,}".format(sum(confirmed))}```')
#     embed.add_field(name="Recovered :", value=f'```{"{:,}".format(sum(recovereds))}```')

#     await covid.send(embed=embed)


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("This command AIN'T FAMILIAR!!")
    elif hasattr(error, "original"):
        if isinstance(error.original, discord.Forbidden):
            await ctx.author.send("Pls give the bot `send_messages`  perms")
    # else:
    #     raise error
    else:
        channel = bot.get_channel(822157424303407114)
        await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')


@bot.event
async def on_guild_join(guild):
    channel = bot.get_channel(822157475209150574)
    await channel.send(f'{guild.owner} has added me to {guild.name} and has a member count of {guild.member_count}')
    embed = discord.Embed(title='Thanks for adding me!!',
                          description=f'***Hello there,\nI\'m `{bot.user.name}` the direct descendant of `X Æ A-12` and I am here to demonstrate how the near future would look like with bots\nIf you would like more of your kind to know me, you may ask your friends to [invite me to their servers](https://discord.com/api/oauth2/authorize?client_id=753018536733048853&permissions=0&scope=bot)***\n\nYou can find my commands by typing {PREFIX}help',
                          color=discord.Colour.teal())
    embed.set_image(
        url='https://www.pixelstalk.net/wp-content/uploads/2016/06/Outer-space-backgrounds-images-screen.jpg')
    embed.set_footer(text='Hope you enjoy')
    await guild.system_channel.send(embed=embed)


@bot.event
async def on_guild_remove(guild):
    channel = bot.get_channel(822157475209150574)
    await channel.send(f'Now {len(bot.guilds)} servers , {guild.owner} has kiked u from {guild.name}')

    conn = sqlite3.connect("prefixes.db")

    c = conn.cursor()

    c.execute(f'DELETE FROM prefixes WHERE serverid = {guild.id}')

    conn.commit()

    conn.close()


# @bot.command(hidden=True)
# async def prin(ctx):
#
#     for i in ctx.bot.guilds:
#         print(f'{i.name}, {i.id}, {i.owner}\n')


# @manipulator(AsciiArt)
# def discord_ascii(image: np.ndarray):
#     image = PIL.Image.fromarray(image)
#     image = image.resize((62, 62))
#     array = np.asarray(image)
#     return create_ascii_art(array)
#
# @bot.command(aliases=["dias", ""], name="discord_ascii")
# async def discord_ascii_command(self, ctx, *,
#                                 member_or_emoji: typing.Union[discord.Member, discord.PartialEmoji] = None):
#     """Make ascii art that fits in a discord message."""
#     async with ctx.typing():
#         raw_image = await self.get_image(ctx, member_or_emoji)
#         process_time, art = await self.timer(discord_ascii, raw_image)
#
#         await ctx.send(f">>> \`\`\`{art}\`\`\`")

bot.run(TOKEN)
# bot.run(TOKEN2)  # test bot
