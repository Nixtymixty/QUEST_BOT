from cogs.quests import QuestCog
from cogs.user import UserCog
import discord
from discord.ext import commands
from config import TOKEN, PREFIX
from database.db import Database
from config import QUEST_POOL, DIFFICULTY_SETTINGS

bot = commands.Bot(command_prefix=PREFIX, intents=discord.Intents.all())
db = Database()


@bot.event
async def on_ready():
	print(f"Bot online as {bot.user}")

@bot.command(name='start')
async def start_cmd(ctx):
	# Initializes user and sends today's quests.
	user_id = ctx.author.id
	assigned, diff, due = db.assign_daily_quests_for_user(user_id)
	quests = db.get_quests(user_id, include_done=False)
	embed = discord.Embed(title="Daily Quests", description=f"Difficulty: {diff}\nAssigned: {assigned} new quests\nDue: {due} UTC")
	for i, row in enumerate(quests, start=1):
		desc = row[1]
		embed.add_field(name=f"[{i}]", value=f"{desc}", inline=False)
	await ctx.send(embed=embed)

@bot.command(name='setdifficulty')
async def setdifficulty_cmd(ctx, *, level: str):
	level_title = level.title()
	if level_title not in DIFFICULTY_SETTINGS:
		await ctx.send(f"Unknown difficulty. Choose from: {', '.join(DIFFICULTY_SETTINGS.keys())}")
		return
	db.set_user(ctx.author.id, difficulty=level_title)
	await ctx.send(f"Difficulty set to {level_title}.")
@bot.command(name='quest')
async def quest_cmd(ctx, index: int):
	success = db.mark_quest_done(ctx.author.id, index)
	if not success:
		await ctx.send("Couldn't mark that quest done. Make sure the index is correct and you have active quests.")
		return
	remaining = db.count_unfinished(ctx.author.id)
	await ctx.send(f"Quest {index} marked complete! Remaining: {remaining}")
	if remaining == 0:
		# All done — optionally reassign or congratulate
		await ctx.send("All quests complete — great job! Difficulty stays the same. Use !start tomorrow for new quests.")


bot.add_cog(QuestCog(bot, db))
bot.add_cog(UserCog(bot, db))



bot.run(TOKEN)