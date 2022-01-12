import sys
import traceback
from itertools import cycle
import nextcord
from nextcord.ext import commands, tasks, ipc
# from nextcord_slash import SlashCommand, SlashCommandOptionType, SlashContext
import datetime
import sqlite3
import logging
import os
from dotenv import load_dotenv
import jishaku


# import typing
"""
COLOR SCHEME:
-info about bot is 0xCBB2FE {muave}
-games 0xFFD35C {orange yellow crayola}
-win/positive 0x7EE081 {Light Green}
-loose/negative 0xCD523C {Cedar Chest}
-translations/verify 0x122C34 {gunmetal}
-cooldown 0xA33B29 {chinese red}
"""

# Starting Loggings
# logger = logging.getLogger('nextcord')
# logger.setLevel(logging.DEBUG)
# handler = logging.FileHandler(
#     filename='moibot.log', encoding='utf-8', mode='w')
# handler.setFormatter(logging.Formatter(
#     '%(asctime)s:%(levelname)s:%(name)s: %(message)s'))
# logger.addHandler(handler)

# load .env file
load_dotenv()
TOKEN = os.getenv("dsc_token")
TOKEN2 = os.getenv("dsc_token2")

PREFIX = ['a-', 'A-']


class MyBot(commands.Bot):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ipc = ipc.Server(
            self, secret_key="youshallnotpass")  # use multicast_port=

    async def on_ipc_ready(self):
        print("[IPC]|ONLINE|")

    async def on_ready(self):
        change_status.start()
        print(f"[BOT]|ONLINE|{nextcord.__version__}")

    async def on_ipc_error(self, endpoint, error):
        print(endpoint, "raised", error)


async def get_prefix(bot, message):
    try:
        conn = sqlite3.connect('moibot.db')
        c = conn.cursor()

        c.execute(
            f"SELECT prefix FROM prefixes WHERE serverid = {message.guild.id}")
        prefix = c.fetchone()

        # print(f'{message.guild.name}, {message.author.name}')
        #
        # if message.guild.id is None:
        #     print('ok')
        #     embed = nextcord.Embed(description='Sry... but for the bot to work u need to add it to a server')
        #     await message.guild.send(embed=embed)

        if prefix is None:
            return commands.when_mentioned_or(*PREFIX)(bot, message)
        elif prefix is not None:
            PREEFIX = [*prefix]
            return commands.when_mentioned_or(*PREEFIX)(bot, message)
        else:
            embed = nextcord.Embed(title='Thanks for adding me!!',
                                   description=f'Aerzik is a general math and science bot for nextcord, it has been under development for the past year. Hope you Enjoy it!!!',
                                   color=0xCBB2FE)
            embed.add_field(name="Developers",
                            value=f"{bot.get_user(732749117075226695)}")
            embed.add_field(
                name="Designers", value=f"{bot.get_user(775653998325792799)}\n{bot.get_user(778571134634819596)}\n{bot.get_user(766974716543762452)}")
            embed.set_thumbnail(url=f'{bot.user.avatar}')
            embed.set_footer(text='Type a-help for the commands')
            return commands.when_mentioned(bot, embed)

    except AttributeError:
        embed = nextcord.Embed(
            description='Pls add my bot to a server to use it', color=nextcord.Colour.blurple())
        embed.set_footer(text="Thank You :)")
        await message.author.send(embed=embed)

bot = MyBot(command_prefix=get_prefix, intents=nextcord.Intents.all())

# slash = SlashCommand(bot)  # Declares slash commands through the client.

cog_extentions = ['cogs.main', 'cogs.mod', 'cogs.emoji', 'cogs.cal', 'cogs.fun', 'cogs.thelp',
                  'cogs.owner', 'cogs.encrypt', 'cogs.utils']

if __name__ == '__main__':
    # bot.load_extension("jishaku")  # this is for debugging only
    for extension in cog_extentions:
        try:
            bot.load_extension(extension)
        except Exception as e:
            print(f'Failed to load extension {extension}', file=sys.stderr)
            traceback.print_exc()


@bot.event
async def on_message(message):
    if message.content.startswith("x-") or message.content.startswith("-X"):
        embed = nextcord.Embed(
            title="Update v1.6", description="With the coming of the new name we have changed our prefix from\n `x- | X-` to `a- | A-` \n For more info go to ", color=0xCD523C)
        await message.channel.send(embed=embed)
    await bot.process_commands(message)


# @slash.slash(name="test")
# async def _test(ctx: SlashContext):
#     embed = nextcord.Embed(title=m"embed test")
#     await ctx.send(content="test", embeds=[embed])


# @slash.slash(name="bruh")
# async def _bruh(ctx: SlashContext):
#     embed = nextcord.Embed(title="embed test")
#     await ctx.send(content="test", embeds=[embed])


status = cycle(['with | a-help | a-abt | a-support | a-suggest |',
                'Forgot prefix? type \'a-sp <new_prefix>\'',
                'Need help? Join our server: https://discord.gg/n4ZyjDGmKj'])


@tasks.loop(seconds=5)
async def change_status():
    await bot.change_presence(status=nextcord.Status.idle, activity=nextcord.Game(next(status)))


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        embed = nextcord.Embed(
            title="Command Error", description="The command you are looking for is unavailable\n Try out our help command `a-help`\nDidnt find it? Give us a suggestion!!`a-s <suggestion>`", color=0xCD523C)
        await ctx.send(embed=embed)
    elif hasattr(error, "original"):
        if isinstance(error.original, nextcord.Forbidden):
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
    embed = nextcord.Embed(title='Thanks for adding me!!',
                           description=f'Aerzik is a general math and science bot for nextcord, it has been under development for the past year. Hope you Enjoy it!!!',
                           color=0xCBB2FE)
    embed.add_field(name="Developers",
                    value=f"{bot.get_user(732749117075226695)}")
    embed.add_field(
        name="Designers", value=f"{bot.get_user(775653998325792799)}\n{bot.get_user(778571134634819596)}\n{bot.get_user(766974716543762452)}")
    embed.set_thumbnail(url=f'{bot.user.avatar}')
    embed.set_footer(text='Type a-help for the commands')
    await guild.system_channel.send(embed=embed)


@bot.event
async def on_guild_remove(guild):
    channel = bot.get_channel(822157475209150574)
    await channel.send(f'Now {len(bot.guilds)} servers , {guild.owner} has kiked u from {guild.name}')

    conn = sqlite3.connect("moibot.db")

    c = conn.cursor()
    c.execute(f'SELECT prefix FROM prefixes WHERE serverid = {guild.id}')
    pre = c.fetchone()
    if pre is None:
        await channel.send("Owner didnt add any prefix to delete")
    else:
        await channel.send(f"Prefix:{pre} was deleted from {guild.name}")
        c.execute(f'DELETE prefix FROM prefixes WHERE serverid = {guild.id}')

    conn.commit()

    conn.close()


# Website app commands


@bot.ipc.route()
async def guild_count(data):
    return len(bot.guilds)


@bot.ipc.route()
async def guilds_in(data):
    guilds = []
    for guild in bot.guilds:
        guilds.append(guild.id)
    return guilds


@bot.command(name='her')
async def guild_icon(ctx):
    guilds = []
    for guild in bot.guilds:
        if guild.icon is None:
            print("this was passes")
            pass

        else:
            print(guild.icon)
            guilds.append(guild.icon)

    await ctx.send(guilds)

if __name__ == "__main__":
    bot.ipc.start()  # start the IPC Server
    bot.run(TOKEN2)  # test bot
    # bot.run(TOKEN)  # real bot
