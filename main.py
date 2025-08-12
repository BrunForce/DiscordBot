import discord
from discord.ext import commands
import yt_dlp
import asyncio

TOKEN = "MTQwNDk2MjMzNDgwMzM2NTk3MQ.GEGjjO.sLjHkBGe1k0npbEGsKo7ovfC3bXRrhdaicS1HE"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

YDL_OPTIONS = {'format': 'bestaudio', 'noplaylist': False}
FFMPEG_OPTIONS = {'options': '-vn'}

@bot.command()
async def play(ctx, *, url):
    voice_channel = ctx.author.voice.channel
    if not voice_channel:
        await ctx.send("Tienes que estar en un canal de voz.")
        return
    vc = await voice_channel.connect()

    with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
        info = ydl.extract_info(url, download=False)
        url2 = info['url']
        vc.play(discord.FFmpegPCMAudio(url2, **FFMPEG_OPTIONS))

@bot.command()
async def stop(ctx):
    for vc in bot.voice_clients:
        await vc.disconnect()

bot.run(TOKEN)
