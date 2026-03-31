import discord
from discord.ext import commands
import yt_dlp
import os
from google import genai
import time

GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
DISCORD_TOKEN = "YOUR_DISCORD_BOT_TOKEN"


client = genai.Client(api_key=GEMINI_API_KEY)


intents = discord.Intents.default()
intents.message_content = True  # Required to read links
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user.name}')

import os



@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if any(x in message.content for x in ["instagram.com", "youtube.com", "youtu.be"]):
        status_msg = await message.channel.send("📥 **Downloading media to 'see' the resources...**")

        try:
            
            file_path = "resource_media.mp4"
            ydl_opts = {
                'outtmpl': 'resource_media.mp4',
                'quiet': True,
                'cookiefile': 'cookies.txt',
                'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'referer': 'https://www.instagram.com/',
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # This actually downloads the file
                ydl.download([message.content])
            
            if not os.path.exists(file_path):
                files = [f for f in os.listdir('.') if f.startswith("resource_media")]
                if not files:
                    raise Exception("Media download failed. Instagram might be blocking the request.")
                file_path = files[0]

            print(f"Uploading {file_path} to Gemini...")
            media_file = client.files.upload(file=file_path)


            
            print("Waiting for file processing...")
            while media_file.state.name == "PROCESSING":
                print(".", end="", flush=True)
                time.sleep(5)
                
                media_file = client.files.get(name=media_file.name)

            if media_file.state.name == "FAILED":
                raise Exception("Gemini failed to process the media file.")
            

            
            prompt = "Look at this media carefully. Extract the names of all fonts, websites, or tools mentioned. Categorize them into folders."
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[media_file, prompt]
            )

            await message.reply(f"✅ **Visual Resources Extracted:**\n\n{response.text}")

            
            os.remove(file_path)

        except Exception as e:
            await message.channel.send(f"⚠️ Error: {str(e)}")
        
        finally:
           
            if file_path and os.path.exists(file_path):
                os.remove(file_path)

    await bot.process_commands(message)

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! I am online.")

bot.run(DISCORD_TOKEN)