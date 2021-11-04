from discord.ext import commands
import discord

import itertools
from datetime import datetime as dt


class Help(commands.HelpCommand):
    def __init__(self, **options):
        super().__init__(verify_checks=True, **options)

    def embedify(self, title: str, description: str) -> discord.Embed:
        """ Returns the default embed used for our help command"""
        embed = discord.Embed(title=title, description=f'{description}\n[Invite To Server]('
                                                       f'https://discord.com/api/oauth2/authorize?client_id'
                                                       f'=753018536733048853&permissions=8&scope=bot)| [Support '
                                                       f'Server](https://discord.gg/n4ZyjDGmKj)\n **Main**\n*`about`*|*`suggest`*|*`support`*',
                              color=0xCBB2FE, timestamp=dt.utcnow())
        embed.set_author(name=self.context.bot.user,
                         icon_url=self.context.bot.user.avatar_url)
        embed.set_footer(icon_url=self.context.bot.user.avatar_url,
                         text=f'Called by: {self.context.author}')
        return embed

    def command_not_found(self, string) -> str:
        return f'Category **{self.clean_prefix}{string}** not found.\n Pls try again..'

    def subcommand_not_found(self, command, string) -> str:
        ret = f'Command `{self.context.prefix}{command.qualified_name.name}` has no subcommands'
        if isinstance(command, commands.Group) and len(command.all_commands) > 0:
            return ret[:-2] + f'named{string}'

    @staticmethod
    def no_category() -> str:
        return "No Category"

    def get_opening_note(self) -> str:
        return f'You can use `{self.clean_prefix}help "category name"` for more info on a category\n' \
               f'Names with `*` have subcommands within them amd cam be used with `{self.clean_prefix}help "command_name"`' \
            # f'Use **`{self.clean_prefix}help "command name"` for more info on a command\n'\

    @staticmethod
    def command_or_group(*obj):
        names = []
        for command in obj:
            if isinstance(command, commands.Group):
                names.append(f'*{command.name}')
            else:
                names.append(f'{command.name}')
        return names

    def full_command_path(self, command, include_prefix: bool = False):
        string = f'| {command.qualified_name} | {command.signature}'

        if any(command.aliases):
            string += ' | Aliases: '
            string += ', '.join(f'|`{alias}`|' for alias in command.aliases)

        if include_prefix:
            string = self.clean_prefix + string

        return string

    async def send_bot_help(self, mapping):
        embed = self.embedify(title='**Commmand List**',
                              description=self.get_opening_note())

        no_category = f'\u200b{self.no_category()}'

        def get_category(command, *, no_cat=no_category):
            cog = command.cog
            return cog.qualified_name if cog is not None else no_cat

        # FIRST SORT
        filtered = await self.filter_commands(self.context.bot.commands, sort=True, key=get_category)
        for category, cmds in itertools.groupby(filtered, key=get_category):
            if cmds:
                # hope = '\u200b | \u200b'.join(self.command_or_group(*cmds))
                hope = ', '.join(self.command_or_group(*cmds))
                embed.add_field(
                    name=f'**{category.title()}**', value=f'```| {hope} |```', inline=True)

        await self.context.send(embed=embed)

    # the rest

    async def send_group_help(self, group):
        embed = self.embedify(title=self.full_command_path(group),
                              description=group.short_doc or "*No special description*")

        filtered = await self.filter_commands(group.commands, sort=False, key=lambda c: c.name)
        if filtered:
            for command in filtered:
                name = self.full_command_path(command)
                if isinstance(command, commands.Group):
                    name = name

                embed.add_field(
                    name=name, value=f'```{command.help}```' or "*No specified command description.*", inline=False)

        if len(embed.fields) == 0:
            embed.add_field(name='No commands',
                            value='This group has no commands?')

        await self.context.send(embed=embed)

    async def send_cog_help(self, cog):
        embed = self.embedify(
            title=cog.qualified_name, description=cog.description or "*No special description*")

        filtered = await self.filter_commands(cog.get_commands())
        if filtered:
            for command in filtered:
                name = self.full_command_path(command)
                if isinstance(command, commands.Group):
                    name = 'Group: ' + name

                embed.add_field(
                    name=name, value=f'```{command.help}```' or "*No specified command description.*", inline=False)

        await self.context.send(embed=embed)

    @staticmethod
    def list_to_string(_list):
        return ', '.join([obj.name if isinstance(obj, discord.Role) else str(obj).replace('_', ' ') for obj in _list])


class NewHelp(commands.Cog, name="Help Command"):
    def __init__(self, bot):
        self._original_help_command = bot.help_command
        bot.help_command = Help()
        bot.help_command.cog = self
        bot.get_command('help').hidden = True
        self.bot = bot

    def cog_unload(self):
        self.bot.help_command = self._original_help_command


def setup(bot):
    bot.add_cog(NewHelp(bot))
