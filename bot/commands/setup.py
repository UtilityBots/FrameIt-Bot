import discord
from discord.ext import commands
from utils.database import get_artist_by_name, create_artist, get_author_id

class SetupCommand(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.command(name='setup')
    
    async def setup(self, ctx, artist_name: str):
        """Enregistre un artiste dans la base de données."""
        discord_id = ctx.author.id
        display_name = ctx.author.display_name
        guild_id = ctx.guild.id

        # Vérifie si l'utilisateur a déjà enregistré un artiste avec ce compte Discord
        existing_discord_id = get_author_id(discord_id)
        if existing_discord_id.data:
            await ctx.send(f"Vous avez déjà enregistré un artiste avec ce compte Discord.")
            return
        
        # Vérifie si l'artiste existe déjà
        existing_artist = get_artist_by_name(artist_name)
        if existing_artist.data:
            await ctx.send(f"L'artiste '{artist_name}' existe déjà.")
            return
        

        # Crée un nouvel artiste
        create_artist(discord_id, artist_name, display_name, guild_id)
        await ctx.send(f"Artiste '{artist_name}' enregistré avec succès !")
        
async def setup(bot):
   await bot.add_cog(SetupCommand(bot))