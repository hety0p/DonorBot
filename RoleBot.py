"""
Okay so before you read the code there are a few things you should know:

1-) I did create a one member server to test the bot, it works with singular colors, but as gradient colors need to be activated by the server
having many boosts, my test server doesn't have them enabled. I'll edit and finalize the bot after it is in rcon. This might be on #bot-commands or a temporary
channel named "testing-bot" or something.

2-) Nef will be added to the list when she joins back, currently I do not have access to her role ID.

3-) The main function of the bot is the one that currently works with the single colors, i'll adjust it for rcon when this is added to rcon.
"""

import discord

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event #this will make sure it gets the right channel and works, the channel ID is a channel in my test server for now since the bot is not added yet.
async def on_ready():
    print(f'Logged in as {client.user}')
    channel = client.get_channel(1424354745489031178)
    if channel:
        await channel.send("I'm working!!")
    else:
        print("Channel not found!")

@client.event #this is the function that works with single role colors, the version that is tested.
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!"):
        hex_code = message.content[1:]
        try:
            color = discord.Color(int(hex_code, 16))
        except ValueError:
            await message.channel.send("Invalid hex! Use format like `!aabbcc`")
            return

        role = message.guild.get_role(1422458148194619424)
        if role:
            try:
                await role.edit(colour=color, reason=f"Changed by {message.author}")
                await message.channel.send(f"Changed `{role.name}` color to #{hex_code}")
            except discord.Forbidden:
                await message.channel.send("I don't have permission to edit this role.")
            except discord.HTTPException as e:
                await message.channel.send(f"Failed to edit role: {e}")
        else:
            await message.channel.send("Role not found!")

"""
This will be added when the bot is added, since the bot is not in rcon yet this role IDs wouldn't work in the test server.
Nef will be added when she comes back.

def is_self_role_edit(user_id: int, role_id: int) -> bool:
    user_role_map = {
        975309964530839552: 1397755510043836416,  # Renko
        1373389191274037351: 1354336958561652778,  # Darth
        223308527781806090: 1377293916889682081,   # Eternal
        1420817523905007770: 1421308350355865731,  # Loki
    }

    return user_role_map.get(user_id) == role_id
"""

#This is the function to detect colors that are too similar to those of Owner, Admin, Mod, Deputy. If the input color is too similar to any of those, the function will return False, and the color change won't be happening.

"""
def is_color_allowed(hex_code: str) -> bool:
    restricted_colors = {
        "Owner": 0xfb03a8,
        "Admin": 0x1aff6f,
        "Mod": 0x2ecc71,
        "Deputy": 0x00ffcc,
    }

    try:
        new_color = int(hex_code.lstrip("#"), 16)
    except ValueError:
        return False

    def to_rgb(value):
        return ((value >> 16) & 0xFF, (value >> 8) & 0xFF, value & 0xFF)

    new_rgb = to_rgb(new_color)

    def color_distance(c1, c2):
        return sum((a - b) ** 2 for a, b in zip(c1, c2)) ** 0.5

    threshold = 50

    for name, restricted_hex in restricted_colors.items():
        if color_distance(new_rgb, to_rgb(restricted_hex)) < threshold:
            print(f"Too similar to {name} ({hex(restricted_hex)})")
            return False

    return True
"""
client.run(here goes my token)
