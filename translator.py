import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES
import pyttsx3

translator = Translator()
engine = pyttsx3.init()

lang_list = list(LANGUAGES.values())
lang_codes = list(LANGUAGES.keys())

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text!")
        return
    src = lang_codes[lang_list.index(src_lang.get())]
    dest = lang_codes[lang_list.index(dest_lang.get())]
    result = translator.translate(text, src=src, dest=dest)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result.text)
    status_label.config(text="✅ Translation Successful!", fg="#00ff99")

def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))
    status_label.config(text="📋 Copied to Clipboard!", fg="#00ff99")

def speak_text():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        engine.say(text)
        engine.runAndWait()
        status_label.config(text="🔊 Speaking...", fg="#00ff99")

def clear_all():
    input_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)
    status_label.config(text="🗑️ Cleared!", fg="#ff6b6b")

def swap_languages():
    src = src_lang.get()
    dest = dest_lang.get()
    src_lang.set(dest)
    dest_lang.set(src)

# ─── Main Window ───
root = tk.Tk()
root.title("AI Language Translator — CodeAlpha")
root.state('zoomed')
root.resizable(True, True)
root.config(bg="#0f0f1a")

# ─── Title Bar ───
title_frame = tk.Frame(root, bg="#1a1a2e", pady=15)
title_frame.pack(fill="x")

tk.Label(title_frame,
         text="🌐  AI Language Translator",
         font=("Helvetica", 22, "bold"),
         bg="#1a1a2e", fg="#a78bfa").pack()

tk.Label(title_frame,
         text="Powered by Google Translate  •  CodeAlpha Internship",
         font=("Helvetica", 9),
         bg="#1a1a2e", fg="#6b7280").pack()

# ─── Language Selection ───
lang_frame = tk.Frame(root, bg="#0f0f1a", pady=10)
lang_frame.pack(fill="x", padx=30)

# Source Language
src_frame = tk.Frame(lang_frame, bg="#1e1e3a",
                     padx=15, pady=10)
src_frame.pack(side="left", expand=True, fill="x", padx=(0,5))

tk.Label(src_frame, text="FROM",
         font=("Helvetica", 8, "bold"),
         bg="#1e1e3a", fg="#a78bfa").pack(anchor="w")

src_lang = ttk.Combobox(src_frame, values=lang_list,
                         width=25, font=("Helvetica", 11))
src_lang.set("english")
src_lang.pack(pady=5)

# Swap Button
swap_frame = tk.Frame(lang_frame, bg="#0f0f1a")
swap_frame.pack(side="left", padx=5, pady=15)

tk.Button(swap_frame, text="⇄",
          font=("Helvetica", 16, "bold"),
          bg="#7c3aed", fg="white",
          bd=0, padx=10, pady=5,
          cursor="hand2",
          command=swap_languages).pack(pady=20)

# Destination Language
dest_frame = tk.Frame(lang_frame, bg="#1e1e3a",
                      padx=15, pady=10)
dest_frame.pack(side="left", expand=True, fill="x", padx=(5,0))

tk.Label(dest_frame, text="TO",
         font=("Helvetica", 8, "bold"),
         bg="#1e1e3a", fg="#a78bfa").pack(anchor="w")

dest_lang = ttk.Combobox(dest_frame, values=lang_list,
                          width=25, font=("Helvetica", 11))
dest_lang.set("hindi")
dest_lang.pack(pady=5)

# ─── Text Areas ───
text_frame = tk.Frame(root, bg="#0f0f1a")
text_frame.pack(padx=30, pady=5, fill="both")

# Input
tk.Label(text_frame, text="✏️  Enter Text",
         font=("Helvetica", 10, "bold"),
         bg="#0f0f1a", fg="#e2e8f0").pack(anchor="w")

input_text = tk.Text(text_frame, height=6, width=80,
                     font=("Helvetica", 11),
                     bg="#1e1e3a", fg="white",
                     insertbackground="white",
                     relief="flat", padx=10, pady=10,
                     bd=0)
input_text.pack(pady=(3,10))

# Output
tk.Label(text_frame, text="🌍  Translated Text",
         font=("Helvetica", 10, "bold"),
         bg="#0f0f1a", fg="#e2e8f0").pack(anchor="w")

output_text = tk.Text(text_frame, height=6, width=80,
                      font=("Helvetica", 11),
                      bg="#1e1e3a", fg="#00ff99",
                      insertbackground="white",
                      relief="flat", padx=10, pady=10,
                      bd=0)
output_text.pack(pady=(3,10))

# ─── Buttons ───
btn_frame = tk.Frame(root, bg="#0f0f1a")
btn_frame.pack(pady=5)

buttons = [
    ("🔄  Translate", "#7c3aed", translate_text),
    ("📋  Copy",      "#059669", copy_text),
    ("🔊  Speak",     "#2563eb", speak_text),
    ("🗑️  Clear",     "#dc2626", clear_all),
]

for text, color, cmd in buttons:
    tk.Button(btn_frame, text=text,
              font=("Helvetica", 11, "bold"),
              bg=color, fg="white",
              bd=0, padx=18, pady=8,
              cursor="hand2",
              activebackground=color,
              activeforeground="white",
              command=cmd).pack(side="left", padx=8)

# ─── Status Bar ───
status_label = tk.Label(root,
                        text="Ready to Translate  🚀",
                        font=("Helvetica", 10),
                        bg="#1a1a2e", fg="#6b7280",
                        pady=8)
status_label.pack(fill="x", side="bottom")

root.mainloop()