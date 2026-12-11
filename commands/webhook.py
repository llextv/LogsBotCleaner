from discord.ext import commands

class Webhook(commands.Cog):
  def __init__(self, bot):
    self.bot = bot

  @commands.command()
  async def webhook(self, ctx):
    if ctx.author.guild_permissions.manage_webhooks:
      webhook = await ctx.channel.create_webhook(name="WebhookAutomatique")
      await ctx.send(f"Webhook créée : {webhook.url}")
    else:
      await ctx.send("Tu n'as pas la permission de créer des webhooks.", delete_after=5)

async def setup(bot):
  await bot.add_cog(Webhook(bot))
