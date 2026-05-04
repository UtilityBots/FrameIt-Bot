import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')


intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.reactions = True

bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    print(f'Logged on as {bot.user}!')
    await bot.load_extension('commands.setup')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
        
    if message.attachments:
        for attachment in message.attachments:
            if attachment.content_type and "image" in attachment.content_type:
                # 1. Création de l'Embed
                embed = discord.Embed(
                    title="🎨 Nouvelle œuvre détectée !",
                    description=f"Proposée par {message.author.mention}",
                    color=discord.Color.blue()
                )
                    
                # 2. On ajoute l'image détectée dans l'Embed
                embed.set_image(url=attachment.url)
                    
                # 3. On ajoute l'avatar de l'artiste en petit
                embed.set_author(name=message.author.display_name, icon_url=message.author.display_avatar.url)

                # 4. Envoi de l'Embed sur Discord
                await message.channel.send(embed=embed)  
    await bot.process_commands(message) 
    

                
@bot.command()
async def ping(ctx):
    await ctx.send("Pong")

bot.run(DISCORD_TOKEN)