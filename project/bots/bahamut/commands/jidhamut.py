from discord.ext import commands
from project.bots.bahamut.bot import BahamutBot


class CommandJidhamut(commands.Cog):
    def __init__(self, bot: BahamutBot) -> None:
        self.bot = bot

    @commands.command(name="jidhamut", help="make bahamut racist")
    async def jidhamut(self, ctx: commands.Context[commands.Bot]) -> None:
        if self.bot.is_chinese:
            await ctx.send("containment protocols activated")
            self.bot.is_chinese = False
        else:
            await ctx.send("im already a racist, what do you want me to say")


async def setup(bot: BahamutBot) -> None:
    await bot.add_cog(CommandJidhamut(bot))
