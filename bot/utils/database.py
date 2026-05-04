from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.getenv('SUPABASE_URL')
KEY = os.getenv('SUPABASE_KEY')

supabase = create_client(URL, KEY)

def create_artist(discord_id, artist_name, display_name, guild_id):
    return supabase.table("artists").insert({
        "discord_id": discord_id,
        "artist_name": artist_name,
        "display_name": display_name,
        "guild_id": guild_id
    }).execute()

def get_artist_by_name(artist_name):
    return supabase.table("artists").select("*").eq("artist_name", artist_name).execute()   

def get_author_id(discord_id):
    return supabase.table("artists").select("*").eq("discord_id", discord_id).execute()