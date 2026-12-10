"""Silent daily check-in popup; runs with the existing Windows Python installation."""

import argparse
from pathlib import Path
import tkinter as tk
from tkinter import font as tkfont


IMAGE = Path(__file__).resolve().parent / "图片库" / "dragon-girl-original-crayon.png"
INK = "#283034"
PURPLE = "#7767be"


def make_window():
    window = tk.Tk()
    window.withdraw()
    window.title("每日签到提醒")
    window.configure(bg="#e7e2f2")
    window.overrideredirect(True)
    window.attributes("-topmost", True)

    card = tk.Frame(window, bg="white", padx=20, pady=16)
    card.pack(fill="both", expand=True, padx=1, pady=1)
    close = tk.Button(card, text="×", command=window.destroy, bg="white",
                      fg="#677176", relief="flat", bd=0, cursor="hand2",
                      font=("Microsoft YaHei UI", 15))
    close.grid(row=0, column=1, sticky="e")

    image = tk.PhotoImage(file=str(IMAGE))
    image = image.subsample(max(1, (max(image.width(), image.height()) + 175) // 176))
    picture = tk.Label(card, image=image, bg="white")
    picture.image = image
    picture.grid(row=0, column=0, rowspan=4, padx=(0, 18))

    text = tk.Frame(card, bg="white")
    text.grid(row=1, column=1, sticky="w")
    tk.Label(text, text="每日签到提醒", bg="white", fg=INK,
             font=("Microsoft YaHei UI", 16, "bold")).pack(anchor="w")
    message = tk.Label(text, text="记得领取星驰和 OpenMinds\n的每日签到奖励。",
                       bg="white", fg=INK, justify="left",
                       wraplength=250,
                       font=("Microsoft YaHei UI", 11))
    message.pack(anchor="w", pady=(12, 0))
    tk.Label(card, text="每天上午 11:00", bg="white", fg=PURPLE,
             font=("Microsoft YaHei UI", 10)).grid(row=2, column=1, sticky="w", pady=12)
    tk.Button(card, text="知道了", command=window.destroy,
              bg=PURPLE, fg="white", activebackground="#6353ab", activeforeground="white",
              relief="flat", bd=0, padx=22, pady=7, cursor="hand2",
              font=("Microsoft YaHei UI", 10, "bold")).grid(row=3, column=1, sticky="e")

    window.bind("<Escape>", lambda event: window.destroy())
    window.update_idletasks()
    width, height = window.winfo_reqwidth(), window.winfo_reqheight()
    # Use the Windows primary monitor working area, keeping clear of the taskbar.
    import ctypes
    from ctypes import wintypes

    area = wintypes.RECT()
    if not ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(area), 0):
        raise ctypes.WinError()
    x = max(area.left, area.right - width - 24)
    y = max(area.top, area.bottom - height - 24)
    window.geometry(f"{width}x{height}+{x}+{y}")
    return window, message


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate hidden UI without showing a popup")
    args = parser.parse_args()
    window, message = make_window()
    if args.check:
        try:
            window.update_idletasks()
            font = tkfont.Font(font=message.cget("font"))
            assert all(font.measure(line) <= message.winfo_reqwidth()
                       for line in message.cget("text").splitlines()), "Reminder text is clipped"
            assert IMAGE.is_file(), "Reminder image is missing"
            print("Hidden UI check passed; geometry:", window.geometry())
            print("Image loaded:", IMAGE.name)
        finally:
            window.destroy()
    else:
        window.deiconify()
        window.mainloop()


if __name__ == "__main__":
    main()
