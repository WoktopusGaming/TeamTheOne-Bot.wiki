from discord.ext import commands
import json
import discord
from discord import Member
import random
import uuid

async def open_account(user):
    users = await get_bank_data()

    if str(user.id) in users:
        return False
    else:
        users[str(user.id)] = {}
        users[str(user.id)]["Wallet"] = 0
        users[str(user.id)]["Bank"] = 0

    with open("db/bank.json", 'w') as f:
        json.dump(users, f)

    return True


async def get_bank_data():
    with open("db/bank.json", 'r') as f:
        users = json.load(f)
    return users

@commands.hybrid_command(brief="Check how many money you have.")
async def wallet(ctx, member:Member = commands.parameter(default=lambda ctx: ctx.author)):
    mem = member or ctx.author  
    await open_account(mem)

    user = mem

    users = await get_bank_data()

    wallet_amt = users[str(user.id)]["Wallet"]
    bank_amt = users[str(user.id)]["Bank"]

    em = discord.Embed(title=f"{mem.name}'s balance.", color=discord.Color.teal())
    em.add_field(name="Multiserver Wallet Balance", value=wallet_amt)
    em.add_field(name="TeamTheOne Wallet Balance", value=bank_amt)
    await ctx.send(embed=em)

@discord.ext.commands.cooldown(1, 15, commands.BucketType.user)
@commands.hybrid_command(brief="Begs someone to give you money.")
async def beg(ctx):
    await open_account(ctx.author)
    user = ctx.author
    users = await get_bank_data()
    earnings = random.randrange(101)
    users[str(user.id)]["Wallet"] += earnings
    with open("db/bank.json", 'w') as f:
        json.dump(users, f)
    await ctx.send(f"Someone gave you {earnings} coins! You added them to your multiserver wallet.")
      



gengui = [947175286787690527]

@commands.hybrid_command(brief="Generates a code able to be redeemed (ADMIN)", help="Generates a code to redeem (needs ADMIN role).")
@discord.ext.commands.has_permissions(administrator=True)
@discord.app_commands.describe(amount = "How many codes to generate", hidemsg = "Hides message from others (send ephemeral)")
async def gen(ctx, amount = commands.parameter(description="How many codes to generate"), hidemsg = commands.parameter(default=True, description="Hides message when invoked (sends ephemeral message), must be True or False")):
    key_amt = range(int(amount))
    f = open("keys.txt", "a")
    show_key = ''
    for x in key_amt:
        key = str(uuid.uuid4())
        show_key += "\n" + key
        f.write(key)
        f.write("\n")

    if len(str(show_key)) == 37:
        show_key = show_key.replace('\n', '')
        if hidemsg == True: 
           await ctx.send(f"Key: {show_key}", ephemeral=True)
           return 0
        if hidemsg == False:
           await ctx.send(f"Key: {show_key}")
           return 0
        else:
           await ctx.send(f"Key: {show_key}")
           return 0
    if len(str(show_key)) > 37:
        if hidemsg == True: 
           await ctx.send(f"Keys: {show_key}", ephemeral=True)
        if hidemsg == False:
           await ctx.send(f"Keys: {show_key}")
        else:
           await ctx.send(f"Keys: {show_key}")
    else:
        await ctx.send("Somthing's wrong")


@commands.hybrid_command()
async def rob(ctx, member:Member):
  users = await get_bank_data()
  if users[str(ctx.author.id)]["Wallet"] <= 150:
    await ctx.send("You cannot rob because you're too poor, and everyone wants to run away from you.")
    return 0
  if users[str(member.id)]["Wallet"] <= 150:
    await ctx.send("You cannot rob a poor, you're crazy?")
    return 0
  num = random.randrange(11)
  if num != 1:
      coinless = random.randrange(151)
      users[str(ctx.author.id)]["Wallet"] -= coinless
      with open("db/bank.json", "w") as f:
        json.dump(users, f)
      await ctx.send(f"Bad luck! {member.display_name} saw you trying to rob his money! He thought you robbed already, so you apologized and lost {coinless} coins.")
      return 0
    
  else:
    coinless = random.randrange(151)
    users[int(ctx.author.id)]["Wallet"] += coinless
    users[int(member.id)]["Wallet"] -= coinless
    with open("db/bank.json", "w") as f:
      json.dump(users, f)
    await ctx.send(f"You successfully robbed {member.display_name} and won {coinless}.")


@discord.app_commands.describe(key = "The key to redeem (UUID-4 format)")
@commands.hybrid_command(brief="For code redeem", help="Redeems code, used normally for economy system.")
async def redeem(ctx, key = commands.parameter(description="The key to redeem (UUID-4 format)")):
    if len(key) == 36:
        with open("used keys.txt") as f:
            if key in f.read():
                em = discord.Embed(color=0xff0000)
                em.add_field(name="Invalid Key", value="Inputed key has already been used!")
                await ctx.send(embed=em)
                return 0
        with open("keys.txt") as f:
            if key in f.read():
                await open_account(ctx.author)
                user = ctx.author
                users = await get_bank_data()
                earnings = random.randrange(126)
                if ctx.guild in gengui:
                  if ctx.guild == 947175286787690527:
                    users[str(user.id)]["Bank"] += earnings
                    em = discord.Embed(color=0x008525)
                    em.add_field(name="Key Redeemed", value=f"Key has now been redeemed. You got {earnings} coins by redeeming this code, and you added it to your TeamTheOne wallet balance.")
                    await ctx.send(embed=em)
                    
                else:
                  users[str(user.id)]["Wallet"] += earnings
                  em = discord.Embed(color=0x008525)
                  em.add_field(name="Key Redeemed", value=f"Key has now been redeemed. You got {earnings} coins by redeeming this code, and you added it to your Multi-Server wallet balance.")
                  await ctx.send(embed=em)
                  
                f = open("used keys.txt", "a")
                f.write(key)
                f.write('\n')
                #f = open("keys.txt", "w+")
                #e = f.readlines()
                #e = [i for i in e if i != key
                #f.write(e)
                with open("db/bank.json", 'w') as f:
                  json.dump(users, f)
                     
            else:
                em = discord.Embed(color=0xff0000)
                em.add_field(name="Invalid Key", value="Inputed key has already been used!")
                await ctx.send(embed=em)
    else:
        em = discord.Embed(color=0xff0000)
        em.add_field(name="Invalid Key", value="An error occured. Check correctly if you written the key correctly.")
        await ctx.send(embed=em)

"""
@discord.ext.commands.has_permissions(administrator=True)
@bot.hybrid_command()
async def addmoney(ctx, money, member:Member):
  if member == ctx.author:
    await ctx.send("You can't add money to yourself!")
  await open_account(member)
  user = member
  users = await get_bank_data()
  earnings = money
  users[str(user.id)]["Wallet"] += earnings
  with open("db/bank.json", 'w') as f:
       json.dump(users, f)
  await ctx.send(f"Succesfully added {earnings} coins to {member}'s Multiserver Wallet")
      """

async def setup(bot):
  bot.add_command(gen)
  bot.add_command(redeem)
  bot.add_command(beg)
  bot.add_command(wallet)