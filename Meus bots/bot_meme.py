import discord
from discord.ext import commands
from bot_logic import gen_pass
import random
import os

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()

# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True

# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix="$", intents=intents)
@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

@bot.command()
async def meme(ctx):
    meme_aleatorio = random.choice(os.listdir('memes'))
    with open(f'memes/{meme_aleatorio}', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)
bot.run("token")