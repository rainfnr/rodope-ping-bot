import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.reactions = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Reaction roles config - Will be filled after setup
REACTION_ROLES = {
    # "message_id": {"emoji": role_id}
}

# Ticket system config
TICKET_CATEGORY_ID = None  # Set this to your ticket category ID
TICKET_COUNTER = 0

@bot.event
async def on_ready():
    print(f'✅ {bot.user} is now online!')
    print(f'✅ Reaction roles bot ready!')
    print(f'✅ Ticket system ready!')
    print(f'✅ In {len(bot.guilds)} server(s)')

@bot.event
async def on_raw_reaction_add(payload):
    """Give role when user reacts"""
    if payload.member.bot:
        return
    
    message_id = str(payload.message_id)
    if message_id not in REACTION_ROLES:
        return
    
    emoji = str(payload.emoji)
    if emoji not in REACTION_ROLES[message_id]:
        return
    
    guild = bot.get_guild(payload.guild_id)
    role_id = REACTION_ROLES[message_id][emoji]
    role = guild.get_role(role_id)
    
    if role:
        try:
            await payload.member.add_roles(role)
            print(f"✅ Gave {role.name} to {payload.member.name}")
        except Exception as e:
            print(f"❌ Error giving role: {e}")

@bot.event
async def on_raw_reaction_remove(payload):
    """Remove role when user removes reaction"""
    guild = bot.get_guild(payload.guild_id)
    member = guild.get_member(payload.user_id)
    
    if member and not member.bot:
        message_id = str(payload.message_id)
        if message_id in REACTION_ROLES:
            emoji = str(payload.emoji)
            if emoji in REACTION_ROLES[message_id]:
                role_id = REACTION_ROLES[message_id][emoji]
                role = guild.get_role(role_id)
                
                if role:
                    try:
                        await member.remove_roles(role)
                        print(f"✅ Removed {role.name} from {member.name}")
                    except Exception as e:
                        print(f"❌ Error removing role: {e}")

@bot.command()
@commands.has_permissions(administrator=True)
async def setup(ctx):
    """Create the ping roles message"""
    
    # Get the emojis from the server
    robux = discord.utils.get(ctx.guild.emojis, id=1370840375245275349)
    limiteds = discord.utils.get(ctx.guild.emojis, id=1419449906816487454)
    dahood = discord.utils.get(ctx.guild.emojis, id=1370831789010063392)
    giveaways = discord.utils.get(ctx.guild.emojis, id=1370842511592915025)
    
    embed = discord.Embed(
        title="RoLimiteds Ping's",
        description=f"{robux} - Robux Stock\n{limiteds} - Limiteds Stock\n{dahood} - Da Hood Stock\n{giveaways} - Giveaways\n\n*Click a button below to get notified :)*",
        color=0xFF1493
    )
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1368124649598095410/1469064175060779089/rodope.png")
    
    view = RoleButtonView()
    message = await ctx.send(embed=embed, view=view)
    
    await ctx.send(f"✅ Ping roles with buttons created!")
    print(f"\nRole buttons message created! Message ID: {message.id}\n")

class RoleButtonView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @discord.ui.button(label="Robux Stock", style=discord.ButtonStyle.blurple, emoji=discord.PartialEmoji(name="robux~1", id=1370840375245275349), custom_id="role_robux")
    async def robux_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(1370836265469214982)
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"✅ Removed {role.mention}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ Added {role.mention}", ephemeral=True)
    
    @discord.ui.button(label="Limiteds Stock", style=discord.ButtonStyle.blurple, emoji=discord.PartialEmoji(name="limiteds~3", id=1419449906816487454), custom_id="role_limiteds")
    async def limiteds_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(1370836211085742131)
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"✅ Removed {role.mention}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ Added {role.mention}", ephemeral=True)
    
    @discord.ui.button(label="Da Hood Stock", style=discord.ButtonStyle.blurple, emoji=discord.PartialEmoji(name="dahood~1", id=1370831789010063392), custom_id="role_dahood")
    async def dahood_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(1370836158208282644)
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"✅ Removed {role.mention}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ Added {role.mention}", ephemeral=True)
    
    @discord.ui.button(label="Giveaways", style=discord.ButtonStyle.blurple, emoji=discord.PartialEmoji(name="giveaways", id=1370842511592915025), custom_id="role_giveaways")
    async def giveaways_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        role = interaction.guild.get_role(1370837956092493975)
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"✅ Removed {role.mention}", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ Added {role.mention}", ephemeral=True)

@bot.command()
@commands.has_permissions(administrator=True)
async def config(ctx, message_id: str, emoji: str, role: discord.Role):
    """Configure a reaction role mapping"""
    if message_id not in REACTION_ROLES:
        REACTION_ROLES[message_id] = {}
    
    REACTION_ROLES[message_id][emoji] = role.id
    await ctx.send(f"✅ Configured: {emoji} → {role.mention}")
    print(f"✅ Configured: {emoji} → {role.name} ({role.id})")

@bot.command()
@commands.has_permissions(administrator=True)
async def showconfig(ctx):
    """Show current reaction role configuration"""
    if not REACTION_ROLES:
        await ctx.send("❌ No reaction roles configured yet!")
        return
    
    config_text = "**Current Configuration:**\n\n"
    for msg_id, roles in REACTION_ROLES.items():
        config_text += f"Message ID: `{msg_id}`\n"
        for emoji, role_id in roles.items():
            role = ctx.guild.get_role(role_id)
            config_text += f"  {emoji} → {role.mention if role else 'Unknown Role'}\n"
        config_text += "\n"
    
    await ctx.send(config_text)

# ============ TICKET SYSTEM ============

@bot.command()
@commands.has_permissions(administrator=True)
async def setup_tickets(ctx):
    """Create ticket system with button"""
    global TICKET_CATEGORY_ID
    
    # Try to find a category named "Tickets" or similar
    category = None
    for cat in ctx.guild.categories:
        if "ticket" in cat.name.lower():
            category = cat
            TICKET_CATEGORY_ID = cat.id
            break
    
    embed = discord.Embed(
        title="🎫 Support Tickets",
        description="Need help? Click the button below to create a ticket!\n\nOur staff will assist you as soon as possible.",
        color=0xFFFFFF
    )
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1368124649598095410/1469064175060779089/rodope.png")
    embed.add_field(name="📝 What to include:", value="• Your issue/question\n• Any relevant details\n• Screenshots if needed", inline=False)
    
    view = TicketButton()
    message = await ctx.send(embed=embed, view=view)
    
    await ctx.send(f"✅ Ticket system created! Category: {category.mention if category else 'None (will create in root)'}")

class TicketButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @discord.ui.button(label="Create Ticket", style=discord.ButtonStyle.green, emoji="🎫", custom_id="create_ticket")
    async def create_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        global TICKET_COUNTER
        TICKET_COUNTER += 1
        
        # Create ticket channel
        guild = interaction.guild
        member = interaction.user
        
        # Get category
        category = None
        if TICKET_CATEGORY_ID:
            category = guild.get_channel(TICKET_CATEGORY_ID)
        
        # Set permissions
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            member: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        
        # Create channel
        channel_name = f"ticket-{member.name}-{TICKET_COUNTER}"
        ticket_channel = await guild.create_text_channel(
            name=channel_name,
            category=category,
            overwrites=overwrites
        )
        
        # Send ticket message
        embed = discord.Embed(
            title=f"🎫 Ticket #{TICKET_COUNTER}",
            description=f"Welcome {member.mention}!\n\nPlease describe your issue and our staff will help you shortly.",
            color=0x00FF00
        )
        embed.set_footer(text="Click 🔒 to close this ticket")
        
        view = TicketControls()
        await ticket_channel.send(f"{member.mention}", embed=embed, view=view)
        
        # Respond to interaction
        await interaction.response.send_message(f"✅ Ticket created: {ticket_channel.mention}", ephemeral=True)
        print(f"✅ Ticket created by {member.name}: {ticket_channel.name}")

class TicketControls(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
    
    @discord.ui.button(label="Close Ticket", style=discord.ButtonStyle.red, emoji="🔒", custom_id="close_ticket")
    async def close_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = discord.Embed(
            title="🔒 Ticket Closed",
            description=f"Ticket closed by {interaction.user.mention}\n\nThis channel will be deleted in 5 seconds.",
            color=0xFF0000
        )
        await interaction.response.send_message(embed=embed)
        
        import asyncio
        await asyncio.sleep(5)
        await interaction.channel.delete()
        print(f"🔒 Ticket closed: {interaction.channel.name}")

@bot.command()
async def close(ctx):
    """Close a ticket (use in ticket channel)"""
    if "ticket-" in ctx.channel.name:
        embed = discord.Embed(
            title="🔒 Ticket Closed",
            description=f"Ticket closed by {ctx.author.mention}\n\nThis channel will be deleted in 5 seconds.",
            color=0xFF0000
        )
        await ctx.send(embed=embed)
        
        import asyncio
        await asyncio.sleep(5)
        await ctx.channel.delete()
    else:
        await ctx.send("❌ This command can only be used in ticket channels!")

if __name__ == "__main__":
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables")
    else:
        bot.run(TOKEN)
