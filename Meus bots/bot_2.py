import discord
from discord.ext import commands
import random
import asyncio

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")


@bot.command()
async def guess(ctx):
    await ctx.send("Guess a number between 1 and 10.")

    def is_correct(message):
        return message.author == ctx.author and message.content.isdigit()

    answer = random.randint(1, 10)

    try:
        guess = await bot.wait_for(
            "message",
            check=is_correct,
            timeout=5.0
        )

    except asyncio.TimeoutError:
        await ctx.send(f"Sorry, you took too long. It was {answer}.")
        return

    if int(guess.content) == answer:
        await ctx.send("You are right!")
    else:
        await ctx.send(f"Oops. It is actually {answer}.")


bot.run("token")