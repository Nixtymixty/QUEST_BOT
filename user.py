from discord.ext import commands
from config import DIFFICULTY_SETTINGS
from database.db import set_user


class UserCommands(commands.Cog):
	def __init__(self, bot):
		self.bot = bot

	@commands.command()
	async def setdifficulty(self, ctx, level: str):
		lvl = level.title()
		if lvl not in DIFFICULTY_SETTINGS:
			return await ctx.send("Difficulty tidak valid.")

		set_user(ctx.author.id, difficulty=lvl)
		await ctx.send(f"Difficulty diubah ke **{lvl}**.")


async def setup(bot):
	await bot.add_cog(UserCommands(bot))