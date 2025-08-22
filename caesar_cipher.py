import tkinter as tk
from tkinter import messagebox

def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            start = 65 if char.isupper() else 97
            if mode == 'encrypt':
                result += chr((ord(char) - start + shift) % 26 + start)
            elif mode == 'decrypt':
                result += chr((ord(char) - start - shift) % 26 + start)
        else:
            result += char
    return result

def process_cipher():
    message = message_entry.get("1.0", tk.END).strip()
    try:
        shift = int(shift_entry.get())
        if shift < 0 or shift > 25:
            messagebox.showerror("Error", "Shift value must be between 0 and 25.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for shift.")
        return
    
    mode = mode_var.get()
    if not message:
        messagebox.showerror("Error", "Please enter a message.")
        return
    if not mode:
        messagebox.showerror("Error", "Please select a mode (Encrypt/Decrypt).")
        return
    
    result = caesar_cipher(message, shift, mode)
    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, result)

root = tk.Tk()
root.title("Caesar Cipher")
root.geometry("400x500")
root.configure(bg="#f0f0f0")

tk.Label(root, text="Message:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
message_entry = tk.Text(root, height=5, width=40)
message_entry.pack(pady=5)

tk.Label(root, text="Shift Value (0-25):", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
shift_entry = tk.Entry(root, width=10)
shift_entry.pack(pady=5)

tk.Label(root, text="Mode:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
mode_var = tk.StringVar(value="encrypt")
tk.Radiobutton(root, text="Encrypt", variable=mode_var, value="encrypt", bg="#f0f0f0", font=("Arial", 10)).pack()
tk.Radiobutton(root, text="Decrypt", variable=mode_var, value="decrypt", bg="#f0f0f0", font=("Arial", 10)).pack()

process_button = tk.Button(root, text="Process", command=process_cipher, bg="#4CAF50", fg="white", font=("Arial", 12))
process_button.pack(pady=20)

tk.Label(root, text="Result:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=10)
result_text = tk.Text(root, height=5, width=40)
result_text.pack(pady=5)

root.mainloop()