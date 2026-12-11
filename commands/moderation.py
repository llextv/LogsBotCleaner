from discord.ext import commands

class Moderation(commands.Cog):
  def __init__(self, bot):
    self.bot = bot

  @commands.command()
  async def clean(self, ctx):
    if ctx.author.guild_permissions.manage_messages:
      await ctx.channel.purge(limit=1500)
      await ctx.send("Tous les messages ont été supprimés.", delete_after=5)
    else:
      await ctx.send("Tu n'as pas la permission de gérer les messages.", delete_after=5)

async def setup(bot):
  await bot.add_cog(Moderation(bot))
