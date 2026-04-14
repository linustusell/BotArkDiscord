import discord
import asyncio
from PIL import ImageGrab
import time
import getpass

DISCORD_TOKEN = getpass.getpass("Introdueix el token de Discord: ")
CHANNEL_ID = 1220889382727454812

PIXEL_X = 1000
PIXEL_Y = 500
BASE_COLOR = (255, 255, 255)
THRESHOLD = 30

intents = discord.Intents.default()
intents.guilds = True
client = discord.Client(intents=intents)


def color_diff(c1, c2):
    return sum(abs(a - b) for a, b in zip(c1, c2))


async def monitor_screen():
    await client.wait_until_ready()

    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        channel = await client.fetch_channel(CHANNEL_ID)

    if channel is None:
        print("ERROR: No s'ha trobat el canal")
        return

    print(f"Vigilant canal: {channel.name}")
    last_alert = 0

    while True:
        img = ImageGrab.grab()
        pixel = img.getpixel((PIXEL_X, PIXEL_Y))

        if color_diff(pixel, BASE_COLOR) > THRESHOLD:
            if time.time() - last_alert > 30:
                last_alert = time.time()
                await channel.send("@everyone, ens estan raidejant")

        await asyncio.sleep(1)


@client.event
async def on_ready():
    print(f"Bot connectat com: {client.user}")
    asyncio.create_task(monitor_screen())


client.run(DISCORD_TOKEN)