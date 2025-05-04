# This code is based on the following example:
# https://discordpy.readthedocs.io/en/stable/quickstart.html#a-minimal-bot
import asyncio
import discord
import os
from discord.ext import commands
from dexer import dexer
from discord import Member
#from pretty_help import DefaultMenu, PrettyHelp

dexer()

bot = commands.Bot(command_prefix='$', intents=discord.Intents.all())
  
@bot.event
async def on_ready():
    print("Bot is online and ready as {0.user}")
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name="Commands | $help | Bot Now 24/7"))
    await bot.load_extension('ext.hello')
    await bot.load_extension("ext.economy")
    #await bot.load_extension("ext.admin")
    await bot.tree.sync()
    await bot.tree.sync(guild=discord.Object(id="947175286787690527"))



@bot.event
async def on_command_error(ctx, error):
  if isinstance(error, commands.CommandOnCooldown):
     em = discord.Embed(colour=0x0000FF)
     em.add_field(name="Whoa! Slow down!", value=f"Slow down! Your command is on cooldown! You just need to wait {round(error.retry_after, 2)} seconds before retrying it again. I'll delete the message in 10 seconds.")
     await ctx.send(embed=em, delete_after=10)


@bot.hybrid_command()
async def clocktimer(ctx, timeinput):
    try:
        try:
            time = int(timeinput)
        except:
            convertTimeList = {'s':1, 'm':60, 'h':3600, 'd':86400, 'S':1, 'M':60, 'H':3600, 'D':86400}
            time = int(timeinput[:-1]) * convertTimeList[timeinput[-1]]
        if time > 86400:
            await ctx.send("I can't manage timers over a day long yet.")
            return
        if time <= 0:
            await ctx.send("Timers don\'t go into negatives :/")
            return
        if time >= 3600:
            message = await ctx.send(f"Timer: {time//3600} hours {time%3600//60} minutes {time%60} seconds")
        elif time >= 60:
            message = await ctx.send(f"Timer: {time//60} minutes {time%60} seconds")
        elif time < 60:
            message = await ctx.send(f"Timer: {time} seconds")
        while True:
            try:
                await asyncio.sleep(1)
                time -= 1
                if time >= 3600:
                    await message.edit(content=f"Timer: {time//3600} hours {time %3600//60} minutes {time%60} seconds")
                elif time >= 60:
                    await message.edit(content=f"Timer: {time//60} minutes {time%60} seconds")
                elif time < 60:
                    await message.edit(content=f"Timer: {time} seconds")
                if time <= 0:
                    await message.edit(content="Ended!")
                    await ctx.send(f"{ctx.author.mention} Your countdown Has ended!")
                    break
            except:
                break
    except:
        await ctx.send(f"Alright, first you gotta let me know how I\'m gonna time **{timeinput}**....")


@discord.ext.commands.cooldown(1, 20, commands.BucketType.user)
@bot.hybrid_command()
@discord.ext.commands.has_permissions(administrator=True)
async def load(ctx, ext):
  await bot.load_extension(ext)
  await ctx.send(f"Extension \"{ext}\" successfully loaded.")
  await bot.tree.sync(guild=discord.Object(id="947175286787690527"))
  await bot.tree.sync()

@discord.ext.commands.cooldown(1, 25, commands.BucketType.user)
@bot.hybrid_command()
@discord.ext.commands.has_permissions(administrator=True)
async def unload(ctx, ext):
  await bot.unload_extension(ext)
  await ctx.send(f"Extension \"{ext}\" successfully unloaded.")
  await bot.tree.sync(guild=discord.Object(id="947175286787690527"))
  await bot.tree.sync()


@discord.ext.commands.cooldown(1, 20, commands.BucketType.user)
@bot.hybrid_command()
@discord.ext.commands.has_permissions(administrator=True)
async def reload(ctx, ext):
  if ext == "all":
    await bot.reload_extension("ext.economy")
    await bot.reload_extension("ext.hello")
    em = discord.Embed(color=0x008525)
    em.add_field(name="Reloaded all extensions", value=f"We successfully reloaded all extensions!")
    await ctx.send(embed=em)
    return 0
  await bot.reload_extension(ext)
  em = discord.Embed(color=0x008525)
  em.add_field(name="Reloaded extension", value=f"We reloaded this extension successfully: \"{ext}\".")
  await ctx.send(embed=em)
  await bot.tree.sync(guild=discord.Object(id="947175286787690527"))
  await bot.tree.sync()



@bot.hybrid_command(alias="say")
async def echo(ctx, message):
  await ctx.send("Sent!", ephemeral=True)
  await ctx.send(message)



@bot.hybrid_command()
@discord.ext.commands.has_permissions(ban_members=True)
async def ban(ctx, member:Member, reason):
  if ctx.message.author.guild_permissions.administrator or ctx.message.author.guild_permissions.ban_members or ctx.message.author.id == "798537646762754079" or ctx.message.author.id == "731537767099531324":
    if member == "798537646762754079" or member == "731537767099531324":
      await ctx.send("Why would I ban my developers??? They brought me to life! Use other bot or ban them by yourself. :D")
      return 0
    else:
      await ctx.guild.ban(member)
      await ctx.send(f"Successfully banned {member} from this server. Reason: {reason} (Written by {ctx.author})")
    


@bot.hybrid_command()
@discord.ext.commands.has_permissions(kick_members=True)
async def kick(ctx, member: Member):
  if ctx.message.author.guild_permissions.administrator or ctx.message.author.guild_permissions.kick_members or ctx.message.author.id == "798537646762754079" or ctx.message.author.id == "731537767099531324":
    await ctx.guild.kick(member)
    await ctx.send(f"Successfully kicked {member} from the server.")
  else:
    await ctx.send(f"Oops! I cannot kick {member} from the server because you either had no permission or that the member you tried to kick is higher than me.")

try:
    bot.run(os.getenv("TOKEN"))
except discord.HTTPException as e:
    if e.status == 429:
        print("The Discord servers denied the connection for making too many requests")
        print("Get help from https://stackoverflow.com/questions/66724687/in-discord-py-how-to-solve-the-error-for-toomanyrequests")
        os.system('restart.py')
        os.system('kill 1')
    else:
        raise e