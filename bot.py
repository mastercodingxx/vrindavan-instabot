from instabot import Bot
import time

# Login to Instagram
bot = Bot()
bot.login(username="YOUR_INSTAGRAM_USERNAME", password="YOUR_PASSWORD")

# List of new members (for demo, replace with actual new followers detection)
new_members = ["new_user1", "new_user2"]  # In real bot, this is fetched dynamically

# Send personalized welcome message
for member in new_members:
    welcome_message = f"🌸 Welcome to Vrindavan GC, @{member}! 🌸\n✨ May your heart be filled with peace and devotion.\n🙏 Enjoy your stay and share your love for Krishna!"
    bot.send_message(welcome_message, [member])
    time.sleep(2)  # wait 2 seconds between messages
