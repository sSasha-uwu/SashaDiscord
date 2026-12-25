from discord.ext import commands
from project.bots.bahamut.bot import BahamutBot


class CommandRicehamut(commands.Cog):
    def __init__(self, bot: BahamutBot) -> None:
        self.bot = bot

    @commands.command(name="ricehamut", help="toggle how yellow bahamut is")
    async def ricehamut(self, ctx: commands.Context[commands.Bot]) -> None:
        if not self.bot.is_chinese:
            await ctx.send("zǎoshang hǎo zhōngguó")
            await ctx.send("xiànzài wǒ yǒu BING CHILLING")
            await ctx.send("wǒ hěn xǐhuān BING CHILLING")
            self.bot.is_chinese = True
        else:
            await ctx.send("chinafication overload")


async def setup(bot: BahamutBot) -> None:
    await bot.add_cog(CommandRicehamut(bot))
