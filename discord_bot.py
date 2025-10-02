import os
from discord.ext import commands

intents = commands.Intents.default()
intents.message_content = True   # 메시지 읽기 필요할 때만
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ 로그인 성공: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("pong!")

if __name__ == "__main__":
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token:
        raise ValueError("⚠️ DISCORD_BOT_TOKEN 환경변수가 설정되지 않았습니다.")
    bot.run(token)
