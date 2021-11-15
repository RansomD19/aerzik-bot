import datetime as dt
import math
import random
import nextcord
from nextcord.ext import commands
import asyncio
import sqlite3
import datetime


class Mod(commands.Cog, name='mod'):
    """
    Here you have some commands which are moderation based and can only be viewed and used by mods, admins and the server owner
    """
    cog_emoji = "🕴"

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE|  MOD |READY')

    # events

    @commands.Cog.listener()
    async def on_member_join(self, member):
        guild = self.bot.get_guild(769636946112544810)
        welcome = guild.get_channel(769636946581651486)
        verified = nextcord.utils.get(
            member.guild.roles, id=824791393603944508)
        mbr = nextcord.utils.get(member.guild.roles, id=779467888054108190)

        await member.add_roles(verified)

        # loop to generate the OTP

        if member.guild == guild:
            nums = [i for i in range(0, 10)]
            random_str = ''
            for _ in range(6):  # this is a temp var '_' rather than i
                index = math.floor(random.random() * 10)
                random_str += str(nums[index])
            # print(random_str)

            # Member join date verify
            if dt.datetime.utcnow() - member.created_at < dt.timedelta(days=20):
                await member.send('Sorry your account has to be atleast ***20 days old*** to join')
            else:
                embed = nextcord.Embed(title='Server Verification',
                                       description=f'Hello `{member.name}`,\nI\'m {self.bot.user.name} nice to meet you\nHeres your verification code: `{random_str}`\n Pls type it in the `{welcome.name}` channel to verify',
                                       color=nextcord.Colour.green())
                await member.send(embed=embed)

                await welcome.send('Please type the code sent in your dm... here', delete_after=20)

                def check(m):
                    return m.content == random_str and m.channel == welcome and m.author.id == member.id

                msg = await self.bot.wait_for('message', check=check)

                if msg:
                    await msg.delete()
                    await member.send(f'You have been ***verified***')
                    await member.add_roles(mbr)
                    await welcome.send(
                        f'**Welcome {msg.author.mention} to {guild.name}** and to begin with u have recieved the '
                        f'`@{mbr.name}` role')

    @commands.command(aliases=['sp'], help='Adds a custom prefix for this server')
    @commands.has_permissions(administrator=True)
    async def setprefix(self, ctx, *, new):
        if len(new) > 4:
            embed = nextcord.Embed(
                description=f'Yikes your prefix cannot exceed `4` characters',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            conn = sqlite3.connect('prefixes.db')
            c = conn.cursor()
            # c.execute("""
            #     CREATE TABLE IF NOT EXISTS prefixes(serverid TEXT, prefix TEXT)
            # """)
            c.execute(
                f"SELECT prefix FROM prefixes WHERE serverid = {ctx.guild.id}")
            pre = c.fetchone()

            if pre is None:
                data = (
                    "INSERT INTO prefixes(name, serverid, owner, prefix) VALUES(?, ?, ?, ?)")
                val = (str(ctx.guild.name), str(
                    ctx.guild.id), str(ctx.guild.owner), new)
                c.execute(data, val)
                await ctx.send(f'Prefix set to: `{new}`')
            elif pre is not None:
                data = ("UPDATE prefixes SET prefix = ? WHERE serverid = ?")
                val = (new, ctx.guild.id)
                c.execute(data, val)
                await ctx.send(f'Prefix updated to: `{new}`')

            conn.commit()
            conn.close()

    @setprefix.error
    async def setprefix_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have admin perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that you have provided the following inputs {ctx.command.signature}\n Ex:`a-setprefix /`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['dp'], help='Sets the prefix to default')
    @commands.has_permissions(administrator=True)
    async def defprefix(self, ctx):
        conn = sqlite3.connect("prefixes.db")
        c = conn.cursor()
        c.execute(
            f"SELECT prefix FROM prefixes WHERE serverid = {ctx.guild.id}")
        pre = c.fetchone()
        if pre is None:
            await ctx.send('You have no `custom prefix` to delete')
        else:
            c.execute(f'DELETE FROM prefixes WHERE serverid = {ctx.guild.id}')
            await ctx.send('Prefix set to default: `a-`')

        conn.commit()
        conn.close()

    @commands.command(help='View ur prefix')
    async def prefix(self, ctx):
        conn = sqlite3.connect("prefixes.db")
        c = conn.cursor()
        c.execute(
            f"SELECT prefix FROM prefixes WHERE serverid = {ctx.guild.id}")
        pre = c.fetchone()
        if pre is None:
            await ctx.send('You have no `custom prefix`')
        else:
            await ctx.send(f'You prefix is : `{str(*pre)}`')

    @commands.command(aliases=['dm'], help='Dms the pinged person')
    @commands.has_permissions(administrator=True)
    async def directmessage(self, ctx, m: nextcord.Member, *, query):
        embed = nextcord.Embed(
            description=f'Server: `{ctx.guild.name}`\n Author: `{ctx.author.name}`\nMessage:\n```{query}```',
            color=0x122C34)
        await m.send(embed=embed)

    @directmessage.error
    async def directmessage_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have admin perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MemberNotFound):
            embed = nextcord.Embed(
                description=f'Hmm, could\'nt find a member with that name is this server',
                color=0xCD523C)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs a are provided {ctx.command.signature} \nEx:`a-dm @BruhMan3000 pls shut. before i ban u:)`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs a are provided {ctx.command.signature} \nEx:`a-dm @BruhMan3000 pls shut. before i ban u:)`',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['r', "clear"],
                      help='Deletes specified amount of messages u can also be specific with terms <mine> dels ur message or <usrself> dels bot\'s message.')
    @commands.has_permissions(manage_messages=True)
    async def pop(self, ctx, amount: int):
        if amount > 1000:
            embed = nextcord.Embed(
                description=f'You:`x-pop 100000`\n Server:O_O', color=0xCD523C)
            embed.set_image(
                url=' https://gifimage.net/wp-content/uploads/2017/11/explosion-transparent-gif-4.gif')
            embed.set_footer(text='min=1 and max=1000')
            await ctx.send(embed=embed)
        else:
            #     end = amount
            #     if specify == "mine":
            #         def is_mine(mine):
            #             return mine.author.id == ctx.author.id

            #         await ctx.channel.purge(limit=amount, check=is_mine)
            #     elif specify == "urself":
            #         def is_urself(urself):
            #             return urself.author.id == self.bot.user.id

            #         await ctx.channel.purge(limit=amount, check=is_urself)

            #     elif specify is None:

            # elif specify == "bots":
            #     b = nextcord.Member
            #
            #     def is_bots(bots):
            #         return bots.author == b.bot
            #
            #     await ctx.channel.purge(limit=amount, check=is_bots)
            await ctx.channel.purge(limit=amount + 1)
            m = await ctx.channel.send('<a:loading:776600024624660481> Pls wait')
            end = amount

            if amount == end:
                await asyncio.sleep(1)
                await m.edit(content='<a:tick:821101133849952256>DONE', delete_after=2)

    @pop.error
    async def pop_error(self, ctx, error):
        if isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'1Pls make sure that the following inputs a are provided {ctx.command.signature} \nEx:`a-pop 100`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.BadArgument):
            embed = nextcord.Embed(
                description=f'2Pls make sure that the following inputs a are provided {ctx.command.signature} \nEx:`a-pop 100`',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have manage message perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'3Pls give the bot manage message perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    # @commands.command(name="reaction-data", aliases=['rd'], help='Find who reacted to your message')
    # async def reaction_data(self, ctx, id: int):
    #     cached = nextcord.Reaction.users().flatten()
    #     await ctx.send(cached)
    #     # cached_msg = nextcord.utils.get(self.bot.messages, id=id)
    #     # for reaction in cached_msg.reactions:
    #     #     reactions = await self.bot.get_reaction_users(reaction)
    #     #     for member in reactions:
    #     #         await ctx.send(member.name)

    @commands.command(aliases=['k'], help='Command to kick members')
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: nextcord.Member, *, reason=None):
        if member == ctx.guild.owner:
            embed = nextcord.Embed(
                description=f'Nah dude u actually thought u can ban ma man **{ctx.guild.owner.name}**.. smh',
                color=0xCBB2FE)
            await ctx.send(embed=embed)
        elif member == ctx.author:
            embed = nextcord.Embed(
                description='K so lemme get this straight y... would u ban yourself?', color=0xCBB2FE)
            await ctx.send(embed=embed)
        if reason is None:
            await member.kick(reason='Yikes!! A reason wasn\'t provided')
        else:
            await member.kick(reason=f'Reason for kick: {reason}')

    @kick.error
    async def kick_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have kick member perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot kick member perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MemberNotFound):
            embed = nextcord.Embed(description=f'Hmm, could\'nt find a member with that name is this server',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['ub'], help='Command to ban members')
    @commands.has_permissions(ban_members=True)
    async def unban(self, ctx, *, member):
        banned_users = await ctx.guild.bans()

        member_name, member_discriminator = member.split('#')
        for ban_entry in banned_users:
            user = ban_entry.user

            if (user.name, user.discriminator) == (member_name, member_discriminator):
                await ctx.guild.unban(user)
                await ctx.channel.send(f"Unbanned: {user.mention}")

    @unban.error
    async def unban_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have ban member perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot ban member perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MemberNotFound):
            embed = nextcord.Embed(description=f'Hmm, could\'nt find a member with that name is this server',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['b'], help='Command to ban members')
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: nextcord.Member, *, reason=None):
        if member == ctx.guild.owner:
            embed = nextcord.Embed(
                description=f'Nah man u actually thought u can ban ma man **{ctx.guild.owner.name}**.. smh',
                color=0xCBB2FE)
            await ctx.send(embed=embed)
        elif member == ctx.author:
            embed = nextcord.Embed(
                description='K so lemme get this straight y... would u ban yourself?', color=0xCBB2FE)
            await ctx.send(embed=embed)
        elif reason is None:
            await member.ban(reason='Yikes!! A reason wasn\'t provided')
        else:
            await member.ban(reason=f'Reason for kick: {reason}')

    @ban.error
    async def ban_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have ban member perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot ban member perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.MemberNotFound):
            embed = nextcord.Embed(description=f'Hmm, could\'nt find a member with that name is this server',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(help='Locks the requested channel')
    @commands.has_permissions(manage_channels=True)
    async def lock(self, ctx, channel: nextcord.TextChannel = None):
        channel = channel or ctx.channel
        await channel.set_permissions(ctx.guild.default_role, send_messages=False)
        await ctx.send("`Channel Locked`🔒")

    @lock.error
    async def lock_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have manage_channels perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.ChannelNotFound):
            embed = nextcord.Embed(
                description='Pls make sure that the channel exists in your server', color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot manage_channels perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(help='Unlocks the requested channel')
    @commands.has_permissions(manage_channels=True)
    async def unlock(self, ctx, channel: nextcord.TextChannel = None):
        channel = channel or ctx.channel
        await channel.set_permissions(ctx.guild.default_role, send_messages=True)
        await ctx.send("`Channel Unlocked`🔓")

    @unlock.error
    async def unlock_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have manage_channels perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.ChannelNotFound):

            embed = nextcord.Embed(
                description='Pls make sure that the channel exists in your server', color=0xCD523C)

            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot manage_channels perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['sl'], help='Locks the requested server')
    @commands.has_permissions(administrator=True)
    async def serverlock(self, ctx):
        guild = ctx.guild

        embed = nextcord.Embed(title='Verify',
                               description='**Are you sure u wanna lock the whole server?** `(y/n)`\n*Warning:This could mess up your `@everyone` perms when u unlock the server later*',
                               color=0xA33B29)
        await ctx.send(embed=embed)

        try:
            def check(m):
                return m.author.id == ctx.author.id

            verify = await self.bot.wait_for('message', check=check, timeout=60)
        except asyncio.TimeoutError:
            await ctx.send('Ok I shall not lock it')
        else:
            if verify.content == 'y':
                for channel in guild.channels:
                    await channel.set_permissions(ctx.guild.default_role, send_messages=False)
                await ctx.send("`Server Locked`🔒")

            elif verify.content == 'n':
                await ctx.send('Ok I shall not lock it')

    @serverlock.error
    async def serverlock_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have admin perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot admin perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.GuildNotFound):
            embed = nextcord.Embed(
                description='Hmm, could\'nt find that server', color=0xCD523C)
            await ctx.send(embed=embed)

        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    @commands.command(aliases=['sunl'], help='Unlocks the requested server')
    @commands.has_permissions(administrator=True)
    async def serverunlock(self, ctx):

        guild = ctx.guild
        for channel in guild.channels:
            await channel.set_permissions(ctx.guild.default_role, send_messages=True)
        await ctx.send("`Server Unlocked`🔓")

    @serverunlock.error
    async def serverunlock_error(self, ctx, error):
        if isinstance(error, commands.MissingPermissions):
            embed = nextcord.Embed(
                description=f'Oof {ctx.author.mention}, you dont have admin perms to use this command',
                color=0xCD523C)
            await ctx.send(embed=embed)

        elif isinstance(error, commands.CommandInvokeError):
            embed = nextcord.Embed(description=f'Pls give the bot admin perms to use this command',
                                   color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.MissingRequiredArgument):
            embed = nextcord.Embed(
                description=f'Pls make sure that the following inputs are provided {ctx.command.signature}',
                color=0xCD523C)
            await ctx.send(embed=embed)
        elif isinstance(error, commands.GuildNotFound):
            embed = nextcord.Embed(
                description='Hmm, could\'nt find that server', color=0xCD523C)
            await ctx.send(embed=embed)
        else:
            channel = self.bot.get_channel(822157424303407114)
            await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

    # @commands.command(aliases=['who', 'exist', 'w'])
    # async def whois(self, ctx):
    #     embed = nextcord.Embed(title=f'About:{ctx.author.name}', description=f'id:{ctx.author.id}', color=0xCBB2FE)
    #     embed.set_thumbnail(url=ctx.author.avatar)
    #     embed.add_field(name='Disc:', value=ctx.author.discriminator)
    #     embed.add_field(name='')
    #     await ctx.send(embed=embed)


def setup(bot):
    bot.add_cog(Mod(bot))
