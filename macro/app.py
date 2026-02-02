import time
import threading
import tkinter as tk
from pynput import keyboard

# ===== State =====
macro_enabled = False
system_active = False
hotkey_char = 'm'  # الافتراضي
delay_ms = 35
pattern = ['w', 'a', 's', 'd']
running = True

kb = keyboard.Controller()

def run_macro():
    global macro_enabled
    while running:
        if macro_enabled and system_active:
            for key in pattern:
                if not macro_enabled or not system_active:
                    break
                kb.press(key)
                kb.release(key)
                time.sleep(delay_ms / 1000)
        time.sleep(0.005)

# ===== Listener الهوتكي =====
def on_press(key):
    global macro_enabled, hotkey_char
    try:
        if system_active:
            if hasattr(key, 'char') and key.char is not None:
                if key.char.lower() == hotkey_char:
                    macro_enabled = True
                    status_label.config(text=f"Macro: ON ({hotkey_char.upper()})", fg="green")
    except:
        pass

def on_release(key):
    global macro_enabled, hotkey_char
    try:
        if hasattr(key, 'char') and key.char is not None:
            if key.char.lower() == hotkey_char:
                macro_enabled = False
                status_label.config(text="Macro: OFF", fg="red")
    except:
        pass

# ===== GUI =====
root = tk.Tk()
root.title("Macro Hotkey Controller")
root.geometry("260x320")
root.resizable(False, False)

tk.Label(root, text="Macro Hotkey (Hold):").pack()
hotkey_entry = tk.Entry(root)
hotkey_entry.insert(0, 'm')
hotkey_entry.pack()

tk.Label(root, text="Delay (ms):").pack()
delay_entry = tk.Entry(root)
delay_entry.insert(0, '35')
delay_entry.pack()

tk.Label(root, text="Macro Pattern:").pack()

def set_wasd():
    global pattern
    pattern = ['w','a','s','d']

def set_dsaw():
    global pattern
    pattern = ['d','s','a','w']

tk.Button(root, text="WASD", command=set_wasd).pack()
tk.Button(root, text="DSAW", command=set_dsaw).pack()

def apply_settings():
    global hotkey_char, delay_ms
    hotkey_char = hotkey_entry.get().lower()
    delay_ms = int(delay_entry.get())

tk.Button(root, text="Apply Settings", command=apply_settings).pack(pady=5)

status_label = tk.Label(root, text="Macro: OFF", fg="red")
status_label.pack(pady=5)

# ===== زر Start / Stop Macro =====
def start_macro():
    global system_active
    apply_settings()  # تحديث الهوتكي و delay
    system_active = True
    status_label.config(text=f"System Active - Press {hotkey_char.upper()}", fg="blue")

def stop_macro():
    global system_active, macro_enabled
    system_active = False
    macro_enabled = False
    status_label.config(text="Macro: OFF", fg="red")

tk.Button(root, text="Start Macro", command=start_macro).pack(pady=5)
tk.Button(root, text="Stop Macro", command=stop_macro).pack(pady=5)

def exit_app():
    global running
    running = False
    root.destroy()

tk.Button(root, text="Exit", command=exit_app).pack(pady=5)

# ===== Threads =====
threading.Thread(target=run_macro, daemon=True).start()
listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()

root.mainloop()
