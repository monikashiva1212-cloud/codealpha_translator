import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator
from gtts import gTTS
from playsound import playsound
import os
import pyttsx3
translated_result = ""
engine = pyttsx3.init()
engine.say("Hello, this is a test")
engine.runAndWait()
def speak_text():
    tts_engine.say("This button is working")
    tts_engine.runAndWait()

# ----------------- INITIALIZE -----------------
translator = Translator()
tts_engine = pyttsx3.init()
voices = tts_engine.getProperty('voices')
tts_engine.setProperty('voice', voices[0].id)  
tts_engine.setProperty('rate', 160)
# ----------------- FUNCTIONS -----------------
def translate_text():
    global translated_result
    src = src_lang_combo.get()
    tgt = tgt_lang_combo.get()
    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text to translate")
        return

    try:
        translated = translator.translate(text, src=src, dest=tgt)
        translated_result = translated.text

        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated_result)
        output_text.config(state=tk.DISABLED)

    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")
def copy_text():
    text = output_text.get("1.0", tk.END).strip()
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", "Text copied to clipboard!")
def speak_text():
    text = output_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Nothing to speak")
        return
    try:
        tts = gTTS(text=text, lang=tgt_lang_combo.get())
        tts.save("voice.mp3")
        playsound("voice.mp3")
        os.remove("voice.mp3")
    except Exception as e:
        messagebox.showerror("TTS Error", str(e))


# ----------------- GUI -----------------
root = tk.Tk()
root.title("🌐 Language Translation Tool")
root.geometry("750x550")
root.config(bg="#e0f7fa")

# Fonts
title_font = ("Segoe UI", 20, "bold")
label_font = ("Segoe UI", 12)
button_font = ("Segoe UI", 12, "bold")

# Title
tk.Label(root, text="Language Translation Tool", font=title_font, bg="#e0f7fa", fg="#00796b").pack(pady=15)

# Input
tk.Label(root, text="Enter text:", font=label_font, bg="#e0f7fa").pack(anchor="w", padx=20)
input_text = tk.Text(root, height=6, font=("Segoe UI", 12))
input_text.pack(padx=20, pady=5, fill="x")

# Language selection
lang_frame = tk.Frame(root, bg="#e0f7fa")
lang_frame.pack(pady=10)

languages = ['en', 'hi', 'fr', 'es', 'de', 'zh-cn', 'ja']

tk.Label(lang_frame, text="Source Language:", font=label_font, bg="#e0f7fa").grid(row=0, column=0, padx=10)
src_lang_combo = ttk.Combobox(lang_frame, values=languages, font=label_font, width=8)
src_lang_combo.grid(row=0, column=1, padx=10)
src_lang_combo.set('en')

tk.Label(lang_frame, text="Target Language:", font=label_font, bg="#e0f7fa").grid(row=0, column=2, padx=10)
tgt_lang_combo = ttk.Combobox(lang_frame, values=languages, font=label_font, width=8)
tgt_lang_combo.grid(row=0, column=3, padx=10)
tgt_lang_combo.set('hi')

# Translate button
translate_btn = tk.Button(root, text="Translate", font=button_font, bg="#00796b", fg="white", command=translate_text)
translate_btn.pack(pady=10, ipadx=10, ipady=5)

# Output
tk.Label(root, text="Translated text:", font=label_font, bg="#e0f7fa").pack(anchor="w", padx=20)
output_text = tk.Text(root, height=6, font=("Segoe UI", 12), state=tk.DISABLED, bg="#f1f8e9")
output_text.pack(padx=20, pady=5, fill="x")

# Buttons Copy & Speak
btn_frame = tk.Frame(root, bg="#e0f7fa")
btn_frame.pack(pady=10)

copy_btn = tk.Button(btn_frame, text="📋 Copy", font=button_font, bg="#0288d1", fg="white", command=copy_text)
copy_btn.grid(row=0, column=0, padx=20, ipadx=10, ipady=5)

speak_btn = tk.Button(btn_frame, text="🔊 Speak", font=button_font, bg="#d32f2f", fg="white", command=speak_text)
speak_btn.grid(row=0, column=1, padx=20, ipadx=10, ipady=5)

root.mainloop()