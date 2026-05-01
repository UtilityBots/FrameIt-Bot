from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.getenv('SUPABASE_URL')
KEY = os.getenv('SUPABASE_KEY')

supabase = create_client(URL, KEY)

def get_artists():
    return supabase.table("artists").select("*").execute()

print (get_artists())