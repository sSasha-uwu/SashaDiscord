from discord.ext import commands
from project.bots.bahamut.bot import BahamutBot


class CommandChinkhamut(commands.Cog):
    def __init__(self, bot: BahamutBot) -> None:
        self.bot = bot

    @commands.command(name="chinkhamut", help="toggle how yellow bahamut is")
    async def chinkhamut(self, ctx: commands.Context[commands.Bot]) -> None:
        self.bot.is_chinese = not self.bot.is_chinese
        if self.bot.is_chinese:
            await ctx.send("zǎoshang hǎo zhōngguó")
            await ctx.send("xiànzài wǒ yǒu BING CHILLING")
            await ctx.send("wǒ hěn xǐhuān BING CHILLING")
        else:
            await ctx.send("what the fuck is a chinese")


async def setup(bot: BahamutBot) -> None:
    await bot.add_cog(CommandChinkhamut(bot))
