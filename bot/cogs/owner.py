from nextcord.ext import commands
import nextcord
import sqlite3
import sys
import os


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

    # @commands.Cog.listener()
    # async def on_raw_reaction_add(self, payload):
    #     if payload.user_id == self.bot.user.id:
    #         pass
    #     else:
    #
    #         dm = nextcord.DMChannel
    #         guild = self.bot.get_guild(769636946112544810)
    #         member = guild.get_member(payload.user_id)
    #         main_m = await dm.fetch_message(member, id=payload.message_id)
    #         role = nextcord.utils.get(guild.roles, id=779467888054108190)
    #         # Computer Roles
    #         js = nextcord.utils.get(guild.roles, id=785951858773721118)
    #         py = nextcord.utils.get(guild.roles, id=785951631770255401)
    #         ht = nextcord.utils.get(guild.roles, id=785953529889161216)
    #         cs = nextcord.utils.get(guild.roles, id=785954055536771143)
    #         c = nextcord.utils.get(guild.roles, id=824801721653133312)
    #         cb = nextcord.utils.get(guild.roles, id=824801765987844127)
    #         dd = nextcord.utils.get(guild.roles, id=785983080434237442)
    #         # Game Roles
    #         mine = nextcord.utils.get(guild.roles, id=824802728751792158)
    #         tl = nextcord.utils.get(guild.roles, id=824802732476071936)
    #         val = nextcord.utils.get(guild.roles, id=824802736096542720)
    #         call = nextcord.utils.get(guild.roles, id=824802738180325427)
    #         csgo = nextcord.utils.get(guild.roles, id=824802732257837066)
    #
    #         home = nextcord.Embed(title='HOME',
    #                              description='<:community:821890753625587752>Community\n<:gaming:821890779089862687>Gaming\n💻Computer\n',
    #                              color=nextcord.Colour.dark_green())  # after this support just adds the role
    #         home.set_footer(text='React to get the roles(Support Server)')
    #         gaming = nextcord.Embed(title='GAMES',
    #                                description='<:minecraft:821875692521259068>Minecraft\n<:tlauncher:821875691024023553>Tlauncher\n<:valorant:821875690857168936>Valorant\n<:call:821888322338160640>CallOfDuty\n<:csgo:821875689987899444>CSGO',
    #                                color=nextcord.Colour.dark_green())
    #         gaming.set_footer(text='React to get the roles(Support Server)')
    #         computer = nextcord.Embed(title='COMPUTER STUFF',
    #                                  description='<:python:821875691048927283>Python\n<:js:821875691229413466>JavaScript\n<:html:821875690798055435>HTML\n<:css:821875690814308422>CSS\n<:c:821876317988978719>C\n<:cb:821876318266196028>C++\n<:cube:824799764830224414>3d/2d Designing',
    #                                  color=nextcord.Colour.dark_green())
    #         computer.set_footer(text='React to get the roles(Support Server)')
    #
    #         buttons = ["<:community:821890753625587752>", "<:gaming:821890779089862687>", "💻"]
    #         buttons2 = ["<:minecraft:821875692521259068>", "<:tlauncher:821875691024023553>",
    #                     "<:valorant:821875690857168936>",
    #                     "<:call:821888322338160640>", "<:csgo:821875689987899444>", "<:home:821891646215028816>"]
    #         buttons3 = ["<:python:821875691048927283>", "<:js:821875691229413466>", "<:html:821875690798055435>",
    #                     "<:css:821875690814308422>",
    #                     "<:c:821876317988978719>", "<:cb:821876318266196028>", "<:cube:824799764830224414>",
    #                     "<:home:821891646215028816>"]
    #         pages = [home, gaming, computer]
    #
    #         if str(payload.emoji) == "<:community:821890753625587752>":
    #             await member.add_roles(role)
    #
    #         elif str(payload.emoji) == "<:gaming:821890779089862687>":
    #             await main_m.delete()
    #             msg2 = await member.send(embed=pages[1])
    #             for button in buttons2:
    #                 await msg2.add_reaction(button)
    #
    #         elif str(payload.emoji) == "<:minecraft:821875692521259068>":
    #             await member.add_roles(mine)
    #
    #         elif str(payload.emoji) == "<:tlauncher:821875691024023553>":
    #             await member.add_roles(tl)
    #
    #         elif str(payload.emoji) == "<:valorant:821875690857168936>":
    #             await member.add_roles(val)
    #
    #         elif str(payload.emoji) == "<:call:821888322338160640>":
    #             await member.add_roles(call)
    #
    #         elif str(payload.emoji) == "<:csgo:821875689987899444>":
    #             await member.add_roles(csgo)
    #
    #         elif payload.emoji.name == "💻":
    #             await main_m.delete()
    #             # Now over here check if the it is the home_page or gaming_page and delete whatever comes
    #             msg3 = await member.send(embed=pages[2])
    #             for button in buttons3:
    #                 await msg3.add_reaction(button)
    #
    #         elif str(payload.emoji) == "<:python:821875691048927283>":
    #             await member.add_roles(py)
    #
    #         elif str(payload.emoji) == "<:js:821875691229413466>":
    #             await member.add_roles(js)
    #
    #         elif str(payload.emoji) == "<:html:821875690798055435>":
    #             await member.add_roles(ht)
    #
    #         elif str(payload.emoji) == "<:css:821875690814308422>":
    #             await member.add_roles(cs)
    #
    #         elif str(payload.emoji) == "<:c:821876317988978719>":
    #             await member.add_roles(c)
    #
    #         elif str(payload.emoji) == "<:cb:821876318266196028>":
    #             await member.add_roles(cb)
    #
    #         elif str(payload.emoji) == "<:cube:824799764830224414>":
    #             await member.add_roles(dd)
    #
    #         elif str(payload.emoji) == "<:home:821891646215028816>":
    #             await main_m.delete()
    #             msg4 = await member.send(embed=pages[0])
    #             for button in buttons:
    #                 await msg4.add_reaction(button)
    #
    #         # Success!! Now u gotta make the on_raw_reaction_remove event and a system to remove reaction if no response
    #
    # @commands.Cog.listener()
    # async def on_raw_reaction_remove(self, payload):
    #     if payload.user_id == self.bot.user.id:
    #         pass
    #     else:
    #         guild = self.bot.get_guild(769636946112544810)
    #         member = guild.get_member(payload.user_id)
    #         role = nextcord.utils.get(guild.roles, id=779467888054108190)
    #         # Computer Roles
    #         js = nextcord.utils.get(guild.roles, id=785951858773721118)
    #         py = nextcord.utils.get(guild.roles, id=785951631770255401)
    #         ht = nextcord.utils.get(guild.roles, id=785953529889161216)
    #         cs = nextcord.utils.get(guild.roles, id=785954055536771143)
    #         c = nextcord.utils.get(guild.roles, id=824801721653133312)
    #         cb = nextcord.utils.get(guild.roles, id=824801765987844127)
    #         dd = nextcord.utils.get(guild.roles, id=785983080434237442)
    #         # Game Roles
    #         mine = nextcord.utils.get(guild.roles, id=824802728751792158)
    #         tl = nextcord.utils.get(guild.roles, id=824802732476071936)
    #         val = nextcord.utils.get(guild.roles, id=824802736096542720)
    #         call = nextcord.utils.get(guild.roles, id=824802738180325427)
    #         csgo = nextcord.utils.get(guild.roles, id=824802732257837066)
    #
    #         if str(payload.emoji) == "<:community:821890753625587752>":
    #             await member.remove_roles(role)
    #
    #         if str(payload.emoji) == "<:minecraft:821875692521259068>":
    #             await member.remove_roles(mine)
    #
    #         elif str(payload.emoji) == "<:tlauncher:821875691024023553>":
    #             await member.remove_roles(tl)
    #
    #         elif str(payload.emoji) == "<:valorant:821875690857168936>":
    #             await member.remove_roles(val)
    #
    #         elif str(payload.emoji) == "<:call:821888322338160640>":
    #             await member.remove_roles(call)
    #
    #         elif str(payload.emoji) == "<:csgo:821875689987899444>":
    #             await member.remove_roles(csgo)
    #
    #         if str(payload.emoji) == "<:python:821875691048927283>":
    #             await member.remove_roles(py)
    #
    #         elif str(payload.emoji) == "<:js:821875691229413466>":
    #             await member.remove_roles(js)
    #
    #         elif str(payload.emoji) == "<:html:821875690798055435>":
    #             await member.remove_roles(ht)
    #
    #         elif str(payload.emoji) == "<:css:821875690814308422>":
    #             await member.remove_roles(cs)
    #
    #         elif str(payload.emoji) == "<:c:821876317988978719>":
    #             await member.remove_roles(c)
    #
    #         elif str(payload.emoji) == "<:cb:821876318266196028>":
    #             await member.remove_roles(cb)
    #
    #         elif str(payload.emoji) == "<:cube:824799764830224414>":
    #             await member.remove_roles(dd)

    @commands.command(hidden=True)
    @commands.is_owner()
    async def db(self, ctx):
        conn = sqlite3.connect("prefixes.db")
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

    @commands.command(help='To change the playing activity of the bot', hidden=True)
    @commands.has_permissions(administrator=True)
    async def activity(self, ctx, *, activity):
        await self.bot.change_presence(activity=nextcord.Game(name=activity))
        await ctx.send(f"Bots activity changed to {activity}")

    @commands.command(help='Shuts the bot down', hidden=True)
    @commands.is_owner()
    async def shutem(self, ctx):
        await ctx.channel.send(f'{self.bot.user.name} has close down')
        await ctx.bot.logout()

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

    # testing events

    # testing commands

    @commands.command(hidden=True)
    async def test1(self, ctx):
        msg = await ctx.author.send('hello')

        await msg.edit(content='bruh')

    # @commands.command(hidden=True)
    # @commands.is_owner()
    # async def test2(self, ctx):
    #     member = ctx.author
    #     guild = self.bot.get_guild(769636946112544810)
    #     welcome = guild.get_channel(769636946581651486)
    #     verified = nextcord.utils.get(member.guild.roles, id=824791393603944508)
    #
    #     home = nextcord.Embed(title='HOME',
    #                          description='<:community:821890753625587752>Community\n<:gaming:821890779089862687>Gaming\n💻Computer\n',
    #                          color=nextcord.Colour.dark_green())  # after this support just adds the role
    #     home.set_footer(text='React to get the roles(Support Server)')
    #
    #     buttons = ["<:community:821890753625587752>", "<:gaming:821890779089862687>", "💻"]
    #
    #     pages = [home]
    #
    #     # loop to generate the OTP
    #
    #     if member.guild == guild:
    #         nums = [i for i in range(0, 10)]
    #         random_str = ''
    #         for _ in range(6):  # this is a temp var '_' rather than i
    #             index = math.floor(random.random() * 10)
    #             random_str += str(nums[index])
    #         # print(random_str)
    #
    #         # Member join date verify
    #         if dt.datetime.utcnow() - member.created_at < dt.timedelta(days=20):
    #             await member.send('Sorry your account has to be atleast ***20 days old*** to join')
    #         else:
    #             embed = nextcord.Embed(title='Server Verification',
    #                                   description=f'Hello `{member.name}`,\nI\'m {self.bot.user.name} nice to meet you\nHeres your verification code: `{random_str}`\n Pls type it in the `{welcome.name}` channel to verify',
    #                                   color=nextcord.Colour.green())
    #             await member.send(embed=embed)
    #
    #             await welcome.send('Please type the code sent in your dm... here', delete_after=20)
    #
    #             def check(m):
    #                 return m.content == random_str and m.channel == welcome and m.author.id == member.id
    #
    #             msg = await self.bot.wait_for('message', check=check)
    #
    #             if msg:
    #                 await msg.delete()
    #                 await member.send(f'You have been ***verified***')
    #                 await member.add_roles(verified)
    #                 await welcome.send(
    #                     f'**Welcome {msg.author.mention} to {guild.name}** and to begin with u have recieved the '
    #                     f'`@{verified.name}` role')
    #
    #                 # REACTION SYSTEM
    #
    #                 msg1 = await member.send(embed=pages[0])
    #                 for button in buttons:
    #                     await msg1.add_reaction(button)

    # @commands.command(hidden=True)
    # async def test(self, ctx):
    #     b = nextcord.Member
    #     bruh = len(nextcord.ContentFilter.all_members)
    #
    #     for bot in self.bot.users:
    #         print(self.bot.users)
    #
    #         if self.bot.users.bot is True:
    #             print(bot)
    # bruh1 = self.bot.users
    # print(bruh1)
    # @commands.command(hidden=True)
    # @commands.is_owner()
    # async def test(self, ctx):
    # @commands.is_owner()
    #     message = await ctx.send("hello")
    #     await asyncio.sleep(5)
    #     await message.edit(content="newcontent")

    # @commands.command(hidden=True)
    # async def test2(self, ctx):
    #     await ctx.send(self.bot.latency * 1000, delete_after=3)

    # @commands.command(hidden=True)
    # @commands.is_owner()
    # async def test3(self, ctx, dm=None):
    #     if dm and ctx.author.guild_permissions.manage_guild:
    #         await ctx.author.send('HELLO')
    #     else:
    #         await ctx.send('HELLO')

    # @commands.command(hidden=True)
    # @commands.is_owner()
    # async def test4(self, ctx, m_id: int, *, message):
    #     member = self.bot.get_user(m_id)
    #     await member.send(message)

    # @commands.command(hidden=True)
    # @commands.is_owner()
    # @commands.cooldown(1, 5, commands.BucketType.default)
    # async def test5(self, ctx):
    #     await ctx.send("hi")

    # @test5.error
    # @commands.is_owner()
    # async def count_error_one(self, ctx, error):
    #     if isinstance(error, nextcord.ext.commands.errors.CommandOnCooldown):
    #         await ctx.send('This command is on a %.2fs cooldown' % error.retry_after, delete_after=1)


def setup(bot):
    bot.add_cog(Owner(bot))
