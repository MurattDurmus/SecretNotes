import tkinter as tk
from PIL import Image, ImageTk
from cryptography.fernet import Fernet
import base64
import hashlib
from tkinter import messagebox

def save_and_encrypt():
    title = title_input.get()  # Başlık girişinden metni al
    message = secret_input.get("1.0", "end-1c")  # Text alanındaki tüm metni al
    master_key = master_input.get()  # Şifre girişinden anahtarı al

    if len(title) == 0 or len(message) == 0 or len(master_key) == 0:
        messagebox.showwarning(title="Hata!", message="Lütfen tüm alanları doldurun.")
    else:
        key = anahtar_uret(master_key)  # 1. Adımdaki fonksiyonu kullandık
        f = Fernet(key)
        message_bytes = message.encode()
        encrypted_message = f.encrypt(message_bytes)

        try:
            with open("my_secret_notes.txt", "a") as data_file:
                # Dosyaya Başlık ve Şifreli Metni alt alta yazıyoruz
                data_file.write(f"\n{title}\n{encrypted_message.decode()}")

            title_input.delete(0, "end")
            master_input.delete(0, "end")
            secret_input.delete("1.0", "end")
            messagebox.showinfo(title="Başarılı", message="Notunuz şifrelendi ve kaydedildi!")

        except Exception as e:
            messagebox.showerror(title="Hata", message=f"Dosya yazılamadı: {e}")

def anahtar_uret(master_key):
    hasher = hashlib.sha256(master_key.encode())
    key = base64.urlsafe_b64encode(hasher.digest())
    return key

def decrypt_notes():
    message_encrypted = secret_input.get("1.0", "end-1c")
    master_key = master_input.get()

    if len(message_encrypted) == 0 or len(master_key) == 0:
        messagebox.showwarning(title="Hata!", message="Lütfen şifreli metni ve master key'i girin.")
    else:
        try:
            key = anahtar_uret(master_key)
            f = Fernet(key)
            decrypted_message = f.decrypt(message_encrypted.encode()).decode()

            secret_input.delete("1.0", "end")
            secret_input.insert("1.0", decrypted_message)

        except Exception:
            messagebox.showerror(title="Hata!", message="Şifre yanlış veya metin şifreli değil!")

pencere = tk.Tk()

image_path = "logo.png"
original_img = Image.open(image_path)
resized_img = original_img.resize((100, 100))

logo = ImageTk.PhotoImage(resized_img)

#ui

logo_label = tk.Label(pencere, image=logo)
logo_label.image = logo
logo_label.pack()

title_label =tk.Label(pencere, text="Enter Your Title")
title_label.pack()

title_input = tk.Entry(pencere)
title_input.pack()

secret_label = tk.Label(pencere, text="Enter Your Secret")
secret_label.pack()

secret_input = tk.Text(pencere, height=10, width=50)
secret_input.pack()
secret_input.pack(padx=20, pady=10)

master_label = tk.Label(pencere, text="Enter Master Key")
master_label.pack()
master_input = tk.Entry(pencere)
master_input.pack(padx=10, pady=10)

save_button = tk.Button(text="Save & Encrypt", command=save_and_encrypt)
save_button.pack(padx=10, pady=10)

decrypt_button = tk.Button(text="Decrypt", command=decrypt_notes)
decrypt_button.pack(padx=10, pady=10)

pencere.mainloop()