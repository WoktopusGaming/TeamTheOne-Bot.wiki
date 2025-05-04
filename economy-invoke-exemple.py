# Imports system to append previous folder to import's searching path
#import sys
#sys.path.append("./")

# Imports the "economy" module in the extension folder
#import ext.economy
# Imports asyncio (required for running ANY DAMN COMMAND unless the file is only for async definitions, aka an extension)
#import asyncio

# Removes previous folder from PATH (if there are other cases of PATH usage)
#sys.path.remove("./")

# Defines an asynchronous function to run an asynchronous command and to print its result
#async def hi():
    #users = await ext.economy.get_users_data()
    #return print(users)

# Runs the asynchronous command
#asyncio.run(hi())

# All of this can run ANYWHERE in the directory of the bot. ANYWHERE. (tested)