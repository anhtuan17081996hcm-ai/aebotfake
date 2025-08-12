import random
import time
import telegram
import os
from datetime import datetime, timedelta
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from ae_bot_config import *
from hook_bank import HOOK_OPEN, HOOK_END, HOOK_CTA
from ae_util import send_image
import tkinter as tk
from tkinter import filedialog

bot = telegram.Bot(token=BOT_TOKEN)
capital = int(INITIAL_CAPITAL)
initial = int(INITIAL_CAPITAL)
current_round = 1

try:
    SESSION_NUMBER = int(SESSION_NUMBER)
except NameError:
    SESSION_NUMBER = 1

try:
    TOTAL_ROUNDS = int(TOTAL_ROUNDS)
except NameError:
    TOTAL_ROUNDS = 20

try:
    DELAY_FIRST_BET = int(DELAY_FIRST_BET)
except NameError:
    DELAY_FIRST_BET = 90

today = datetime.now().strftime('%d%m%Y')
SESSION_ID = f"PHIEN-{SESSION_NUMBER}-{today}"

# =============================
def send(msg):
    try:
        bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode=telegram.ParseMode.HTML)
    except telegram.error.RetryAfter as e:
        time.sleep(e.retry_after + 1)
        bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode=telegram.ParseMode.HTML)

# =============================
def get_random_hook(total_rounds):
    phong_cach = random.choice(list(HOOK_OPEN.keys()))
    hooks = HOOK_OPEN[phong_cach]
    hooks_selected = random.choices(hooks, k=total_rounds)
    return hooks_selected

# =============================
def send_opening(hooks):
    opening_hook = (
        "🎯 Chiến lược dựng sẵn – đội hình sẵn sàng – không vào là trễ sóng!\n\n"
        "🔥 Chúc anh em giữ vững tâm lý – entry mạnh tay – win đậm từng lệnh!"
    )

    msg = (
        f"🚀 <b>BẮT ĐẦU PHIÊN {SESSION_ID}</b>\n"
        f"🧾 Vốn khởi điểm: {initial:,}đ\n"
        f"{opening_hook}"
    )

    keyboard = [
        [
            InlineKeyboardButton("📩 Vào nhóm báo bàn", url="https://t.me/troly_ta"),
            InlineKeyboardButton("👑 Liên hệ Admin", url="https://t.me/duyet_nhom")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    gif_path = os.path.join("assets", "start.gif")
    if os.path.exists(gif_path):
        with open(gif_path, 'rb') as gif:
            bot.send_animation(chat_id=CHAT_ID, animation=gif, caption=msg, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)
    else:
        bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)

    time.sleep(DELAY_FIRST_BET)

# =============================
def send_closing():
    profit = capital - initial
    percent = round((profit / initial) * 100, 2)
    status = "WIN" if profit > 0 else "LOSE"
    emoji = "✅" if profit > 0 else "❌"
    hook_end = random.choice(HOOK_END[status])

    msg = (
        f"{emoji} <b>KẾT PHIÊN {SESSION_ID}</b>\n"
        f"🧞 Vốn cuối: {capital:,}đ\n"
        f"💰 Lời/lỗ: {profit:,}đ ({percent:.2f}%)\n"
        f"📉 {hook_end}"
    )

    keyboard = [
        [
            InlineKeyboardButton("📩 Vào nhóm báo bàn", url="https://t.me/troly_ta"),
            InlineKeyboardButton("👑 Liên hệ Admin", url="https://t.me/duyet_nhom")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    gif_path = os.path.join("assets", "end.gif")
    if os.path.exists(gif_path):
        with open(gif_path, 'rb') as gif:
            bot.send_animation(chat_id=CHAT_ID, animation=gif, caption=msg, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)
    else:
        bot.send_message(chat_id=CHAT_ID, text=msg, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)

    # Gửi nội dung giới thiệu bot – kèm ảnh text content nếu có
    msg_intro = (
        "🤖 <b>BOT GIAO DỊCH ẢO – <i>LẬP TRÌNH CHUẨN WIN</i></b>\n"
        "🔐 <b><i>Bám sát quy trình</i></b> – kiểm soát vốn – <b><i>tâm lý vững</i></b>.\n"
        "📈 <b><i>Lãi đều</i></b> – không lo cháy – <i>chơi an toàn, hiệu quả</i>.\n"
        "🚀 <b><i>Trải nghiệm phiên tiếp theo để thấy sự khác biệt!</i></b>\n\n"
        "👉 <b>THAM GIA NGAY</b> 👇"
    )

    img_path = os.path.join("assets", "cta_invite.jpg")
    if os.path.exists(img_path):
        with open(img_path, 'rb') as img:
            bot.send_photo(chat_id=CHAT_ID, photo=img, caption=msg_intro, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)
    else:
        bot.send_message(chat_id=CHAT_ID, text=msg_intro, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)

# =============================
def place_bet(personality):
    global capital, current_round

    if capital <= 0:
        send("🥨 <b>HOOK GÃY</b> – Vốn về 0, kết thúc phiên!")
        return False

    tile = random.choice([5, 10, 15, 20])
    amount = int(initial * tile / 100)
    hook = personality[current_round - 1]

    img_prefix = f"p{SESSION_NUMBER}_l{current_round}_"
    result_img = None
    side = None
    outcome = None

    for filename in os.listdir("results"):
        if filename.startswith(img_prefix):
            parts = filename.replace(".jpg", "").split("_")
            if len(parts) == 4:
                player_code = parts[2]  # 1=PLAYER, 2=BANKER
                outcome_code = parts[3] # 1=WIN, 2=LOSE, 3=TIE

                side = 'PLAYER' if player_code == '1' else 'BANKER'
                outcome = {'1': 'WIN', '2': 'LOSE', '3': 'TIE'}[outcome_code]
                result_img = os.path.join("results", filename)
                break

    if not result_img:
        outcome = random.choice(['WIN', 'LOSE'])
        side = random.choice(['PLAYER', 'BANKER'])

    image_path = f"assets/{side.lower()}.jpg"

    msg = (
        f"🎯 <b>LỆNH #{current_round}</b>\n"
        f"→ [{tile}%] – {hook}\n"
        f"→ {tile}% = {amount:,}đ\n"
        f"→ Cửa: {side}"
    )

    keyboard = [
        [
            InlineKeyboardButton("📩 Vào nhóm báo bàn", url="https://t.me/troly_ta"),
            InlineKeyboardButton("👑 Liên hệ Admin", url="https://t.me/duyet_nhom")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    with open(image_path, 'rb') as img:
        bot.send_photo(chat_id=CHAT_ID, photo=img, caption=msg, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)

    time.sleep(random.randint(18, 22))

    if outcome == "WIN":
        capital_change = amount
        emoji = "✅"
        note = random.choice(HOOK_CTA)
    elif outcome == "LOSE":
        capital_change = -amount
        emoji = "❌"
        note = "🪯 Giữ form – chuẩn bị hồi!"
    else:
        capital_change = 0
        emoji = "⚖️"
        note = "🟰 Kết quả hòa – giữ vững phong độ!"

    capital += capital_change

    msg_result = (
        f"{emoji} <b>{outcome} #{current_round}</b> | {'+' if capital_change > 0 else ''}{capital_change:,}đ\n"
        f"\n🪙 Vốn còn: {capital:,}đ\n"
        f"{note}"
    )

    if result_img and os.path.exists(result_img):
        with open(result_img, 'rb') as img:
            bot.send_photo(chat_id=CHAT_ID, photo=img, caption=msg_result, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)
    else:
        bot.send_message(chat_id=CHAT_ID, text=msg_result, parse_mode=telegram.ParseMode.HTML, reply_markup=reply_markup)

    current_round += 1
    time.sleep(3)
    return True

# =============================
def run_bot():
    personality = get_random_hook(TOTAL_ROUNDS)
    send_opening(personality)

    for _ in range(TOTAL_ROUNDS):
        if not place_bet(personality):
            break

    send_closing()

if __name__ == "__main__":
    run_bot()
