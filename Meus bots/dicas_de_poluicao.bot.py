import discord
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


@bot.command()
async def poluicao(ctx):
    await ctx.send("Poluição é qualquer alteração ecológica que prejudica o meio ambiente, a saúde dos seres vivos ou o bem-estar da população. Ela acontece quando o ser humano introduz na natureza matérias ou energia em quantidades tão altas que o próprio ecossistema não consegue absorver ou se regenerar")

@bot.command()
async def combaterpoluicao(ctx):
    await ctx.send("Para combater a poluição de forma eficiente, é necessário um esforço conjunto que envolve atitudes individuais, ações de empresas e políticas públicas governamentais. Como a poluição assume diferentes formas (ar, água, solo), o combate precisa acontecer em várias frentes ao mesmo tempo")

@bot.command()
async def microplastico(ctx):
    await ctx.send("Os microplásticos são minúsculas partículas de plástico que medem menos de 5 milímetros de tamanho. Eles são divididos em duas categorias principais:\n" 
    "Microplásticos primários: Fabricados propositalmente desse tamanho, como as microesferas usadas em esfoliantes cosméticos, pastas de dente e pellets industriais de resina\n\n"

    "Microplásticos secundários: Formados pela quebra de pedaços maiores de plástico (como garrafas, sacolas e pneus) devido à ação do sol, do vento e das ondas\n\n"

    "Qual é o perigo dos microplásticos?\n\n"

    "O grande risco dessas partículas está no fato de serem praticamente invisíveis e indestrutíveis, acumulando-se no meio ambiente e nos seres vivos. Os principais perigos são:\n\n"

    "1. Contaminação da cadeia alimentar\n\n"

    "Pequenos animais marinhos, como peixes e plâncton, confundem os microplásticos com comida. Como o plástico não é digerido, ele se acumula no estômago deles. Quando animais maiores (ou humanos) comem esses peixes, o plástico é transferido para cima na cadeia alimentar.\n\n"

    "2. Absorção de toxinas perigosas\n\n"

    "O plástico funciona como uma 'esponja' no oceano. Ele atrai e fixa poluentes químicos altamente tóxicos que já estão na água, como pesticidas e metais pesados. Ao serem ingeridos, esses químicos são liberados dentro do corpo dos animais.\n\n"

    "3. Riscos para a saúde humana\n\n"

    "Pesquisas recentes já detectaram microplásticos no sangue humano, pulmões, placenta e até no leite materno. Embora os estudos sobre os impactos a longo prazo ainda estejam em andamento, cientistas alertam que essas partículas podem causar inflamações, distúrbios hormonais e transportar substâncias cancerígenas.\n\n"

    "4. Poluição invisível da água e do ar\n\n"
    
    "Eles estão presentes na água da torneira, na água engarrafada e até no ar que respiramos. Um dos maiores emissores de microplásticos na atmosfera é o desgaste dos pneus de carros no asfalto e a lavagem de roupas de tecidos sintéticos (como poliéster), que soltam fiapos plásticos na máquina de lavar.")

@bot.command()
async def combatermicroplastico(ctx):
    await ctx.send("Para combater o microplástico, devemos agir na fonte reduzindo o consumo de plásticos descartáveis, substituindo roupas de tecidos sintéticos por fibras naturais (como algodão e linho) e evitando cosméticos que contenham microesferas plásticas na fórmula. No âmbito doméstico, o uso de filtros especiais nas máquinas de lavar e purificadores de água por osmose reversa ajudam a barrar essas partículas, enquanto indústrias e governos precisam investir urgentemente em saneamento básico avançado, leis de proibição de plásticos de uso único e tecnologias de biorremediação com bactérias para degradar os resíduos já existentes.")

bot.run("token")