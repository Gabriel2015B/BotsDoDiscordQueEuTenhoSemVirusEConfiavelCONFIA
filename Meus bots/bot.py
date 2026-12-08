import discord
from discord.ext import commands
from bot_logic import gen_pass

# A variável intents armazena as permissões do bot
intents = discord.Intents.default()

# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True

# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')


@bot.event
async def on_message(message):

    # Não responder às próprias mensagens
    if message.author == bot.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send("Hello!")

    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")

    elif message.content.startswith('Paga a coxinha pra mim?'):
        await message.channel.send(
            'Claro! QUE NÃO! A coxinha é sua, então você mesmo paga!'
        )

    elif message.content.startswith('Te adicionei no server'):
        await message.channel.send('Então eu sou adicionado ao server, faço comandos e não te trago um banquete de sushi grátis?')
    elif message.content.startswith('Gere uma senha'):
        await message.channel.send("sua senha " + gen_pass(15))

    # Permite que os comandos do commands.Bot sejam processados
    await bot.process_commands(message)

bot.run("token")