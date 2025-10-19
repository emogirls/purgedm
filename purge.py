import discord
import asyncio

token = input("Enter Token: ")

class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged in as {self.user.name}')
        print("Enter the channel ID where you want to delete the bot's messages:")
        try:
            channel_id = int(input("Channel ID: "))
            channel = self.get_channel(channel_id)

            if not channel:
                print("Invalid channel ID or bot cannot access the channel.")
                await self.close()
                return

            print(f"Purging messages sent by {self.user.name} in the channel with a 1.5-second delay...")
            try:
                async for message in channel.history(limit=None):
                    if message.author == self.user:
                        print(f"Deleting message: {message.content}")
                        await message.delete()
                        await asyncio.sleep(1.5)  # Add delay of 1.5 seconds
            except discord.Forbidden:
                print("The bot does not have permission to read or delete messages in this channel.")
            except discord.NotFound:
                print("Channel or message not found.")
            except Exception as e:
                print(f"An error occurred: {e}")

            print("Purge complete!")
        except ValueError:
            print("Invalid channel ID format. Please enter a valid number.")
        finally:
            await self.close()

client = MyClient()
client.run(token, bot=False)
