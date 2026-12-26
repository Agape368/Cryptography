import tkinter as tk
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def encrypt_data():
    # Generate a random 128-bit (16-byte) key
    key = get_random_bytes(16)
    msg = message_box.get().encode("utf-8")

    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(msg)

    # Clear boxes and show hex values
    key_box.delete(0, tk.END)
    key_box.insert(0, key.hex())

    nonce_box.delete(0, tk.END)
    nonce_box.insert(0, cipher.nonce.hex())

    tag_box.delete(0, tk.END)
    tag_box.insert(0, tag.hex())

    cipher_box.delete(0, tk.END)
    cipher_box.insert(0, ciphertext.hex())

def decrypt_data():
    key = bytes.fromhex(key_box.get())
    nonce = bytes.fromhex(nonce_box.get())
    tag = bytes.fromhex(tag_box.get())
    ciphertext = bytes.fromhex(cipher_box.get())

    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    original = cipher.decrypt_and_verify(ciphertext, tag)

    result_box.delete(0, tk.END)
    result_box.insert(0, original.decode("utf-8"))

window = tk.Tk()
window.title("AES-GCM Encryption Tool")
window.geometry("420x380")

tk.Label(window, text="Message to Encrypt:").pack()
message_box = tk.Entry(window, width=50)
message_box.pack()

tk.Button(window, text="Encrypt", command=encrypt_data).pack(pady=6)

tk.Label(window, text="Secret Key (Hex):").pack()
key_box = tk.Entry(window, width=50)
key_box.pack()

tk.Label(window, text="Nonce (Hex):").pack()
nonce_box = tk.Entry(window, width=50)
nonce_box.pack()

tk.Label(window, text="Tag (Hex):").pack()
tag_box = tk.Entry(window, width=50)
tag_box.pack()

tk.Label(window, text="Ciphertext (Hex):").pack()
cipher_box = tk.Entry(window, width=50)
cipher_box.pack()

tk.Button(window, text="Decrypt", command=decrypt_data).pack(pady=6)

tk.Label(window, text="Decrypted Message:").pack()
result_box = tk.Entry(window, width=50)
result_box.pack()

window.mainloop()
