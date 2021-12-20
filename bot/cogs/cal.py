import nextcord
from nextcord.ext import commands
import math
import datetime
import wolframalpha
from dotenv import load_dotenv
import os

load_dotenv()
WOLF = os.getenv("wolf_api")


class Maths(commands.Cog, name='maths'):
    """
    This is a bot calculator
    """
    cog_emoji = "🧮"

    def __init__(self, bot):
        self.bot = bot

    # events
    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE| MATH |READY')

    # commands
    @commands.command(aliases=['cal'], help='Calcultes for `/`, `*`, `+`, `-`')
    async def calculate(self, ctx, num1: float, oper, num2: float):

        if oper == '/':
            await ctx.send(num1 / num2)

        elif oper == '*':
            await ctx.send(num1 * num2)

        elif oper == '+':
            await ctx.send(num1 + num2)

        elif oper == '-':
            await ctx.send(num1 - num2)

    @calculate.error
    async def calculate_error(self, ctx, error):
        if isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description=f"Pls leave space between each argument\nEx: `x-cal 1 + 1` or use `x-wa 1+1`",
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f"Pls leave space between each argument\nEx: `x-cal 1 + 1` or use `x-wa 1+1`",
                color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['cy'], help='Finds the amount and compound interest compunded anually')
    async def compoundyear(self, ctx, P: float, R: float, T: float):
        Amount = float(P * (1 + R / 100) ** T)
        CI = float(P - Amount)
        embed = nextcord.Embed(
            description=f'*Principle:* {P}\t*Rate:* {R}\t*Time:* {T}\n\n***Amount:*** {Amount}\n\n***Compund:*** {CI}',
            color=0xCBB2FE)
        await ctx.send(embed=embed)

    @compoundyear.error
    async def compoundyear_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f"Pls remember to provide an input for <P> Principle, <R> Rate, <n> Time\n Ex: `x-cy 12 12 12`",
                color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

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
            embed = nextcord.Embed(description='Sorry theres no info on the query you requested',
                                   color=nextcord.Colour.blurple())
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandOnCooldown):
            embed = nextcord.Embed(
                description=f'Pls wait {ctx.author.name} you are on a %.2fs cooldown' % error.retry_after,
                color=0xA33B29)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(description='Pls provide an input for <query>\n Ex:`x-wa hello`',
                                   color=nextcord.Colour.orange())
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['ch'], help='Finds the amount and compound interest compounded half yearly')
    async def compoundedhalf(self, ctx, P: float, R: float, T: float):
        Amount = float(P * (1 + R / 200) ** (2 * T))
        CI = float(P - Amount)
        embed = nextcord.Embed(
            description=f'*Principle:* {P}\t*Rate:* {R}\t*time:* {T}\n\n***Amount:*** {Amount}\n\n***Compund:*** {CI}',
            color=0xCBB2FE)
        await ctx.send(embed=embed)

    @compoundedhalf.error
    async def compoundhalf_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f"Pls remember to provide an input for <P> Principle, <R> Rate, <T> Time\n Ex: `x-ch 12 12 12`",
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['si'], help='Finds the simple interest')
    async def simpleinterest(self, ctx, P: float, R: float, T: float):
        SI = float(P * T * R / 100)
        Amount = float(SI + P)
        embed = nextcord.Embed(
            description=f'*Principle:* {P}\t*Rate:* {R}\t*time:* {T}\n\n***Amount:*** {Amount}\n\n***Simple:*** {SI}',
            color=0xCBB2FE)
        await ctx.send(embed=embed)

    @simpleinterest.error
    async def simpleinterest_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f"Pls remember to provide an input for <P> Principle, <R> Rate, <T> Time\n Ex: `x-si 12 12 12`",
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['cub'],
                      help='Finds the Total or Lateral Surface Area or Volume of a Cuboid')
    async def cuboid(self, ctx, kind, L: float, B: float, H: float):
        if kind == 'tsa':
            TSA = float(2 * ((L * B) + (B * H) + (H * L)))
            embed = nextcord.Embed(
                description=f'TSA of Cuboid = {TSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'lsa':
            LSA = float(2 * (L + B) * H)
            embed = nextcord.Embed(
                description=f'LSA of Cuboid = {LSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'v':
            V = float(L * B * H)
            embed = nextcord.Embed(
                description=f'V of Cuboid = {V}', color=0xCBB2FE)
            await ctx.send(embed=embed)

    @cuboid.error
    async def cuboid_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls remember to provide an input for <kind> tsa/lsa/v, <L> length, <B> breadth, <H> height\nEx: `x-cub lsa 24 12 6`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['cu'],
                      help='Finds the Total or Lateral Surface Area or Volume of a Cube')
    async def cube(self, ctx, kind, S: float):
        if kind == 'tsa':
            TSA = float(6 * S ** 2)
            embed = nextcord.Embed(
                description=f'TSA of Cube= {TSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'lsa':
            LSA = float(4 * S ** 2)
            embed = nextcord.Embed(
                description=f'LSA of Cube= {LSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'v':
            V = float(S ** 3)
            embed = nextcord.Embed(
                description=f'V of Cube = {V}', color=0xCBB2FE)
            await ctx.send(embed=embed)

    @cube.error
    async def cube_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls remember to provide an input for <kind> tsa/lsa/v, <S> side\nEx: `x-cu lsa 12`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['cyl'],
                      help='Finds the Total or Lateral Surface Area or Volume of a Cylinder')
    async def cylinder(self, ctx, kind, r: float, h: float):
        if kind == 'tsa':
            TSA = float(2 * math.pi * r * (r + h))
            embed = nextcord.Embed(
                description=f'TSA of Cube= {TSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'lsa':
            LSA = float(2 * math.pi * r * h)
            embed = nextcord.Embed(
                description=f'LSA of Cube= {LSA}', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if kind == 'v':
            V = float(math.pi * (r ** 2) * h)
            embed = nextcord.Embed(description=f'V of Cuboid = {V}', color=0xCBB2FE
                                   )
            await ctx.send(embed=embed)

    @cylinder.error
    async def cylinder_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls remember to provide an input for <kind> tsa/lsa/v, <r> radius, <h> height\nEx: `x-cyl lsa 24 12`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')


def setup(bot):
    bot.add_cog(Maths(bot))
