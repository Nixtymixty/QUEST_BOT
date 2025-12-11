from discord.ext import commands, tasks

BASE_QUEST_COUNT = 1
QUEST_INTERVAL = 3600

@commands.command() # pyright: ignore[reportUndefinedVariable]
async def start(self, ctx):
	user_id = ctx.author.id
	self.db.add_user(user_id)
	await ctx.send("Quest system started! Gunakan `!quest` untuk cek status.")


@commands.command()
async def quest(self, ctx):
	user_id = ctx.author.id
	user = self.db.get_user(user_id)

	if not user:
		return await ctx.send("Kamu belum memulai, ketik `!start`")

	diff = user[1]
	pending = user[2]

	await ctx.send(f"Difficulty kamu: **{diff}**\nPending quest: **{pending}**")


@commands.command()
async def done(self, ctx):
	user_id = ctx.author.id
	user = self.db.get_user(user_id)

	if not user or user[2] == 0:
		return await ctx.send("Tidak ada quest untuk diselesaikan!")

	new_pending = max(0, user[2] - 1)
	self.db.update_user(user_id, pending=new_pending)

	await ctx.send(f"Quest diselesaikan! Sisa quest: **{new_pending}**")


@tasks.loop(seconds=QUEST_INTERVAL)
async def quest_checker(self):
	guilds = self.bot.guilds
	for guild in guilds:
		for member in guild.members:
			if member.bot:
				continue
			user = self.db.get_user(member.id)
			if user:
				difficulty = user[1]
				pending = user[2]

				# Tambah quest otomatis setiap interval
				new_pending = pending + (BASE_QUEST_COUNT + difficulty - 1)
				self.db.update_user(member.id, pending=new_pending)

				try:
					await member.send(f"Kamu punya quest baru! Total pending: **{new_pending}**")
				except:
					pass