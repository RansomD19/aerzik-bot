import discord
from discord.ext import commands
import asyncio
import datetime


class Main(commands.Cog, name='main'):   # add name here to change the class name
    """
    More info on the bot, how to support lastest updates etc.
    """

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print("[BOT]|ONLINE| MAIN |READY")

    # commands

    @commands.command(aliases=['abt', 'ab'], help='How to use the bot commands', hidden=True)
    async def about(self, ctx):

        page1 = discord.Embed(title='How to use the bot?\nx-help',
                              description='Gives a list of all the bot\'s commands', color=0xD5D6D7)
        page1.set_image(
            url='https://media.discordapp.net/attachments/766440117757280306/810213528430182440/unknown.png?width=508&height=418')
        page1.set_footer(text='Page1/3')

        page2 = discord.Embed(title='x-help Maths', description='You can also get more info on each command',
                              color=0xD5D6D7)
        page2.set_image(
            url='https://media.discordapp.net/attachments/766440117757280306/810214402338586634/unknown.png?width=453&height=432')
        page2.set_footer(text='Page2/3')

        # page3 = discord.Embed(title='Required Perms', description='We suggest you make role for the bot with the following perms **manage_messages**(*for emojis and the pop command*), **kick_members**(*to kick members using the bot*), **ban_members**(*to ban members using the bot*), and **admin**(*to dm members of the server, lock channels, lock the server*)\n\nNote: make sure that you have the roles given above', color=0xD5D6D7)
        # page3.set_footer(text='Page3/3')

        page3 = discord.Embed(
            title='Further Help', description='For further help and bot announcemnts join the [support server](https://discord.gg/n4ZyjDGmKj) and if u have a suggestion for the bot type `x-s <suggestion>`', color=0xD5D6D7)
        page3.set_footer(text='Page3/3')

        about_pages = [page1, page2, page3]
        buttons = ["⏪", "◀", "▶", "⏩"]
        state = 0

        msg = await ctx.send(embed=about_pages[state])

        for button in buttons:
            await msg.add_reaction(button)

        while True:
            try:
                reaction, user = await self.bot.wait_for("reaction_add", check=lambda reaction, user: user == ctx.author and reaction.emoji in buttons, timeout=60.00)

            except asyncio.TimeoutError:
                embed = about_pages[state]
                embed.set_footer(
                    text='The bot will no longer read ur reactions')

                await msg.clear_reactions()

            else:
                prev_page = state

                if reaction.emoji == "⏪":
                    state = 0

                elif reaction.emoji == "◀":
                    if state > 0:
                        state -= 1

                elif reaction.emoji == "▶":
                    if state < len(about_pages) - 1:
                        state += 1

                elif reaction.emoji == "⏩":
                    state = len(about_pages) - 1

                for button in buttons:
                    await msg.remove_reaction(button, ctx.author)

                if state != prev_page:
                    await msg.edit(embed=about_pages[state])

    @commands.command(aliases=['su', 'invite'], help='Support links and thinks that may benefit the owner', hidden=True)
    async def support(self, ctx):
        embed = discord.Embed(color=0xD5D6D7)
        embed.set_author(name='Help our bot grow!!')
        embed.add_field(name='Links:',
                        value='-[Invite to Server-admin](https://discord.com/api/oauth2/authorize?client_id=753018536733048853&permissions=8&scope=bot)\n-[Support Server](https://discord.gg/n4ZyjDGmKj)\n-[Invite to Server](https://discord.com/api/oauth2/authorize?client_id=753018536733048853&permissions=4257705079&scope=bot)')
        embed.add_field(name='Vote Here',
                        value='-[Top.gg](https://top.gg/bot/753018536733048853/vote)\n-[Discord Bot List](https://discordbotlist.com/bots/ae/upvote)')
        await ctx.send(embed=embed)

    @commands.command(aliases=['s'], help='Give a suggestion to the owner on how to improve the bot', hidden=True)
    @commands.cooldown(1, 30, commands.BucketType.user)
    async def suggest(self, ctx, *, suggestion):
        embed = discord.Embed(
            description=f'Server: `{ctx.guild.name}`\n Author: `{ctx.author.name}`\nSuggestion:\n```{suggestion}```',
            color=0xD5D6D7)
        owner = self.bot.get_user(732749117075226695)
        await owner.send(embed=embed)
        await ctx.message.add_reaction('<:tick:821101133849952256>')

    @suggest.error
    async def suggest_error(self, ctx, error):
        if isinstance(error, commands.CommandOnCooldown):
            embed = discord.Embed(
                description=f'Pls wait {ctx.author.name} you are on a %.2fs cooldown' % error.retry_after, color=0xA33B29)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')


def setup(bot):
    bot.add_cog(Main(bot))
