from typing import Optional, Set
from nextcord.ext import commands
import nextcord
import os
import itertools
from datetime import datetime as dt
from dotenv import load_dotenv
load_dotenv()
PREFIX = os.getenv("prefix")

# Dropdown cog selector menu


class HelpDropdown(nextcord.ui.Select):
    def __init__(self, options: "list[nextcord.SelectOption]"):
        super().__init__(placeholder="Select Category",
                         min_values=1, max_values=1, options=options)

    async def callback(self, interaction: nextcord.Interaction):
        return await super().callback(interaction)

# Main Help menu class


class HelpMenu(nextcord.ui.View):
    def __init__(self, help_command: "NewHelp", options: "list[nextcord.SelectOption]", *, timeout: Optional[float] = 120.0):
        super().__init(timeout=timeout)
        self.add_item(HelpDropdown(options))
        self._help_command = help_command

    async def interaction_check(self, interaction: nextcord.Interaction) -> bool:
        return self._help_command.context.author == interaction.user


class Help(commands.HelpCommand):
    def __init__(self, **options):
        super().__init__(verify_checks=True, **options)

    def embedify(self, title: str, description: str) -> nextcord.Embed:
        """ Returns the default embed used for our help command"""
        embed = nextcord.Embed(title=title, description=f'{description}\n[Invite To Server](https://discord.com/api/oauth2/authorize?client_id=753018536733048853&permissions=536267320439&redirect_uri=https%3A%2F%2Faerzik.xyz%2Fcallback&scope=bot%20applications.commands)| [Support '
                               f'Server](https://discord.gg/n4ZyjDGmKj)\n **Main**\n*`about`*|*`suggest`*|*`support`*',
                               color=0xCBB2FE, timestamp=dt.utcnow())
        # embed.set_author(name=self.context.bot.user,
        #                  icon_url=self.context.bot.user.avatar)
        embed.set_footer(icon_url=self.context.author.avatar,
                         text=f'Called by: {self.context.author}')
        return embed

    def command_not_found(self, string) -> str:
        return f'Category **{PREFIX}{string}** not found.\n Pls try again..'

    def subcommand_not_found(self, command, string) -> str:
        ret = f'Command `{self.context.prefix}{command.qualified_name.name}` has no subcommands'
        if isinstance(command, commands.Group) and len(command.all_commands) > 0:
            return ret[:-2] + f'named{string}'

    @staticmethod
    def no_category() -> str:
        return "No Category"

    def get_opening_note(self) -> str:
        return f'You can use `{PREFIX}help "category name"` for more info on a category\n' \
               f'Names with `*` have subcommands within them and can be used with `{PREFIX}help "command_name"`' \
            # f'Use **`{PREFIX}help "command name"` for more info on a command\n'\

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
            string = PREFIX + string

        return string

    async def send_bot_help(self, mapping):
        emoji = getattr(commands.Cog, "cog_emoji", None)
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
                    name=f'{emoji} **{category.title()}**', value=f'```| {hope} |```', inline=True)

        await self.context.send(embed=embed)
        print(mapping)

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

    async def send_cog_help(self, cog: commands.Cog):
        emoji = getattr(cog, "cog_emoji", None)
        embed = self.embedify(
            title=f"{emoji} {cog.qualified_name.title()}", description=cog.description or "*No special description*")

        filtered = await self.filter_commands(cog.get_commands())
        if filtered:
            for command in filtered:
                name = self.full_command_path(command)
                if isinstance(command, commands.Group):
                    name = 'Group: ' + name

                embed.add_field(
                    name=name, value=f'```{command.help}```' or "*No specified command description.*", inline=False)

        await self.context.send(embed=embed)

    # still wrkin on it
    async def send_command_help(self, command: commands.Command):
        emoji = hasattr(command.cog, "cog_emoji", None)
        return await super().send_command_help(command)

    @staticmethod
    def list_to_string(_list):
        return ', '.join([obj.name if isinstance(obj, nextcord.Role) else str(obj).replace('_', ' ') for obj in _list])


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
