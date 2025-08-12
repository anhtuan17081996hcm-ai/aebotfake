import tkinter as tk
from tkinter import messagebox, filedialog
import os

def save_config():
    try:
        config_values = {
            "BOT_TOKEN": entry_token.get(),
            "CHAT_ID": entry_chat_id.get(),
            "INITIAL_CAPITAL": entry_capital.get(),
            "TOTAL_ROUNDS": entry_rounds.get(),
            "DELAY_BETWEEN_ROUNDS": entry_delay_round.get(),
            "DELAY_BETWEEN_SESSIONS": entry_delay_session.get(),
            "SESSION_NUMBER": entry_session_num.get(),
            "DELAY_FIRST_BET": entry_delay_first.get(),
            "BUTTON_JOIN_GROUP": entry_button_group.get(),
            "BUTTON_CONTACT_ADMIN": entry_button_admin.get()
        }

        with open("ae_bot_config.py", "w", encoding="utf-8") as f:
            for k, v in config_values.items():
                f.write(f"{k} = '{v}'\n")

        messagebox.showinfo("Thành công", "Đã lưu cấu hình thành công!")
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))

app = tk.Tk()
app.title("CẤU HÌNH BOT AE")

labels = [
    "Token Bot Telegram:",
    "Chat ID nhóm chính:",
    "Vốn khởi điểm:",
    "Tổng số lệnh mỗi phiên:",
    "Delay giữa các lệnh (giây):",
    "Delay giữa các phiên (phút):",
    "Số thứ tự phiên hôm nay:",
    "Delay bắt đầu phiên (giây):",
    "Nút vào nhóm báo bàn:",
    "Nút liên hệ Admin:"
]

entries = []

for i, label in enumerate(labels):
    tk.Label(app, text=label).grid(row=i, column=0, padx=5, pady=5, sticky='w')
    entry = tk.Entry(app, width=50)
    entry.grid(row=i, column=1, padx=5, pady=5)
    entries.append(entry)

entry_token, entry_chat_id, \
entry_capital, entry_rounds, entry_delay_round, entry_delay_session, \
entry_session_num, entry_delay_first, \
entry_button_group, entry_button_admin = entries

tk.Button(app, text="LƯU CẤU HÌNH", command=save_config, bg="green", fg="white").grid(row=len(labels), column=0, columnspan=2, pady=10)

app.mainloop()
