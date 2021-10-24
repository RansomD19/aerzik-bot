import discord
from discord.ext import commands
from datetime import datetime


class ComingSoon(commands.Cog, name='verify'):
    """
    Any guesses on wuts comin up?
    """

    def __init__(self, bot):
        self.bot = bot

    # events
    @commands.Cog.listener()
    async def on_ready(self):
        print('[BOT]|ONLINE|  VER |READY')

        @commands.command(aliases=['m', 'moc', 'moscd'], help='Decrypts and encrypts to and from morse code')
        async def morsecode(self, ctx, mode, *, secret):
            try:
                m = secret.upper()
                MORSE_CODE_DICT = {'A': '.-', 'B': '-...',
                                   'C': '-.-.', 'D': '-..', 'E': '.',
                                   'F': '..-.', 'G': '--.', 'H': '....',
                                   'I': '..', 'J': '.---', 'K': '-.-',
                                   'L': '.-..', 'M': '--', 'N': '-.',
                                   'O': '---', 'P': '.--.', 'Q': '--.-',
                                   'R': '.-.', 'S': '...', 'T': '-',
                                   'U': '..-', 'V': '...-', 'W': '.--',
                                   'X': '-..-', 'Y': '-.--', 'Z': '--..',
                                   '1': '.----', '2': '..---', '3': '...--',
                                   '4': '....-', '5': '.....', '6': '-....',
                                   '7': '--...', '8': '---..', '9': '----.',
                                   '0': '-----', ', ': '--..--', '.': '.-.-.-',
                                   '?': '..--..', '/': '-..-.', '-': '-....-', '+': '.-.-.',
                                   '(': '-.--.', ')': '-.--.-', '\n': '\n', "'": '.----.'}

                # Function to encrypt the string
                # according to the morse code chart
                def encrypt(mess):
                    cipher = ''
                    for letter in mess:
                        if letter != ' ':

                            # Looks up the dictionary and adds the
                            # correspponding morse code
                            # along with a space to separate
                            # morse codes for different characters
                            cipher += MORSE_CODE_DICT[letter] + ' '
                        else:
                            # 1 space indicates different characters
                            # and 2 indicates different words
                            cipher += ' '

                    return cipher

                # Function to decrypt the string
                # from morse to english
                def decrypt(mess):
                    # extra space added at the end to access the
                    # last morse code
                    global i
                    mess += ' '

                    decipher = ''
                    citext = ''
                    for letter in mess:

                        # checks for space
                        if letter != ' ':

                            # counter to keep track of space
                            i = 0

                            # storing morse code of a single character
                            citext += letter

                        # in case of space
                        else:
                            # if i = 1 that indicates a new character
                            i += 1

                            # if i = 2 that indicates a new word
                            if i == 2:

                                # adding space to separate words
                                decipher += ' '
                            else:

                                # accessing the keys using their values (reverse of encryption)
                                decipher += list(MORSE_CODE_DICT.keys())[list(MORSE_CODE_DICT
                                                                              .values()).index(citext)]
                                citext = ''

                    return decipher

                if mode == 'de' or mode == 'decrypt':
                    await ctx.send(f'```{decrypt(m)}```')
                    await ctx.message.add_reaction('<a:tick:821101133849952256>')

                if mode == 'en' or mode == 'encrypt':
                    await ctx.send(f'```{encrypt(m)}```')
                    await ctx.message.add_reaction('<a:tick:821101133849952256>')

            except ValueError as v:
                channel = self.bot.get_channel(822157424303407114)
                await channel.send(f'```{v}``` at `{datetime.datetime.utcnow()}`')

            else:
                raise Exception

        @morsecode.error
        async def morsecode_error(self, ctx, error):
            if isinstance(error, commands.MissingRequiredArgument):
                embed = discord.Embed(
                    description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-m en never gonna give u up`\n`a-m de -. . ...- . .-.  --. --- -. -. .-  --. .. ...- .  ..-  ..- .--.`',
                    color=0xCD523C)
                await ctx.send(embed=embed)

            elif isinstance(error, commands.MissingRequiredArgument):
                embed = discord.Embed(
                    description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-m en never gonna give u up`\n`a-m de -. . ...- . .-.  --. --- -. -. .-  --. .. ...- .  ..-  ..- .--.`',
                    color=0xCD523C)
                await ctx.send(embed=embed)

            else:
                channel = self.bot.get_channel(822157424303407114)
                await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')

        @commands.command(aliases=["en", "eng"], help="Enigma Machine simulator")
        async def enigma(self, ctx,     alpha: int, beta: int, gama: int, *, input):

            # for debugging u can right click enigma and uncomment print functions
            Enigma = enigma.enigma(
                {"b": 'a', ' ': ' ', 'e': 'z'}, alpha=alpha, beta=beta, gama=gama)

            embed1 = discord.Embed(
                title="Enigma Machine", description=f"```{Enigma.encrypt_text(input)}```\n[Click here for more info](https://www.youtube.com/watch?v=a3Z7zEc7AXQ)", color=0x122C34)
            embed1.set_thumbnail(
                url="https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fschooladvisor.my%2Fadmin%2Fuploads%2Fimages%2FNewsbanners%2F9697%2F5ab49e8233b66.jpg&f=1&nofb=1")
            await ctx.send(embed=embed1)

            # dm the settings
            embed2 = discord.Embed(
                title="Settings", description=f"[From Message](https://discord.com/channels/{ctx.guild.id}/{ctx.channel.id}/{ctx.message.id})\n`x-enigma {alpha} {beta} {gama} <input>`", color=0x122C34)
            embed2.add_field(
                name="Rotors", value=f"Alpha: {alpha}\nBeta: {beta}\nGama: {gama}", inline=True)
            await ctx.author.send(embed=embed2)

        @enigma.error
        async def enigma_error(self, ctx, error):
            if isinstance(error, commands.MissingRequiredArgument):
                embed = discord.Embed(
                    description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-e 1 2 3 never gonna give u up`',
                    color=0xCD523C)
                await ctx.send(embed=embed)

            elif isinstance(error, commands.CommandInvokeError):
                embed = discord.Embed(
                    description=f'Pls make sure that the inputs {ctx.command.signature} are provided\nEx:\n`a-e 1 2 3 never gonna give u up`',
                    color=0xCD523C)
                await ctx.send(embed=embed)
            else:
                channel = self.bot.get_channel(822157424303407114)
                await channel.send(f'```{error}``` at `{datetime.datetime.utcnow()}`')


def setup(bot):
    bot.add_cog(ComingSoon(bot))
