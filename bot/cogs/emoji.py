import nextcord
from nextcord.ext import commands


class Emojis(commands.Cog, name="emojis"):
    """
    Try out some animated emojis
    """
    cog_emoji = "😃"

    def __init__(self, bot):
        self.bot = bot

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandInvokeError):
            embed = discord.Embed(
                description=f'Pls give the bot manage message perms to use this command', color=discord.Colour.orange())
            await ctx.send(embed=embed)

    # Adding events
    @commands.Cog.listener()
    async def on_ready(self):
        print("[BOT]|ONLINE|EMOJIS|READY")

    # Adding commands
    @commands.command()
    async def intensifies(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:glowinfrog:767402345557393449>")

    @commands.command()
    async def dance(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:dance:767391310578581526>")

    @commands.command()
    async def nyancat(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:nyancat:767391313578295299>")

    @commands.command()
    async def platypus(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:platypus:767391317184610324>")

    @commands.command()
    async def poof(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:poof:767391317616885770>")

    @commands.command()
    async def squidward(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:squidward:767391320750293065>")

    @commands.command()
    async def ahh(self, ctx):
        await ctx.message.delete()
        await ctx.send("<a:bruh:767391321614581780>")

    @commands.command()
    async def kirby(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:kirby:801412850069405746>')

    @commands.command()
    async def glitch(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:glitch:801412848156540988>')

    @commands.command()
    async def wutcat(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:wut_cat:801412850169806888>')

    @commands.command()
    async def ping(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:pinggg:801412847741566996>')

    @commands.command()
    async def partybirb(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:partybirb:850877174394519582>')

    @commands.command()
    async def musik_birb(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:musik_birb:850028532087914546>')

    @commands.command()
    async def spongeboi_groove(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:spongeboi_groove:850028592280895518>')

    @commands.command()
    async def squidward_dance(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:squidward_dance:850029498610221086>')

    @commands.command()
    async def smh(self, ctx):
        await ctx.message.delete()
        await ctx.send('<a:smh:850879915343872024>')
# "<a:bruh:760587700465434684>" * 5


def setup(bot):
    bot.add_cog(Emojis(bot))
