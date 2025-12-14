import discord
import random
import asyncio
from discord.ext import commands
from datetime import timedelta

TOKEN = "MTQ0OTY3MzkxMjcwNjEzODE4Mw.GZwz29.Q8tJKS18KN0kxPdR4LcUJ-a0GOaHfzuNdas23k"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

TRIGGER_CHANCE = 0.0003  # 0.03%

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.event
async def on_message(message):
    # Ignore bots
    if message.author.bot:
        return

    if random.random() < TRIGGER_CHANCE:
        guild = message.guild
        if not guild:
            return

        members = [
            m for m in guild.members
            if not m.bot and m.timed_out_until is None
        ]

        if not members:
            return

        victim = random.choice(members)

        try:
            # Step 1
            await message.channel.send("hello")
            await asyncio.sleep(5)

            # Step 2
            await message.channel.send("Now lets see")
            await asyncio.sleep(10)

            # Step 3
            await message.channel.send(
                f"Probability is a cruel god {victim.mention}"
            )

            # Step 4: timeout
            await victim.timeout(
                timedelta(minutes=10),
                reason="Sorry lololol"
            )

        except discord.Forbidden:
            await message.channel.send(
                "Nevermind ga bisa, you all got lucky"
            )

    await bot.process_commands(message)

bot.run(TOKEN)
