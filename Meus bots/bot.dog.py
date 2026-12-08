import discord
import requests
from discord.ext import commands

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()

# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True

# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')


def get_dog_image_url():
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('dog')
async def dog(ctx):
    '''Chama a função get_duck_image_url e envia a imagem do cachorro.'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)
bot.run("token")