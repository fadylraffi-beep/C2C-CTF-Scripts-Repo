import base64
from Crypto.Cipher import AES
from Crypto.Hash import SHA256

# 1. Data Base64 dari terminal kamu sebelumnya
encoded_data = "3o2Gh52pjRk80IPvITp8KUly+kDGXo7qAlPo2Ff1+IOWW1ziNAoboyBZPX6R4JvNXZ4iWwc662Nv/rMPLdwrIb3D4tTbOg/vi0NKaPfToj0="
full_data = base64.b64decode(encoded_data)

# 2. Ambil IV (16 byte pertama) dan Ciphertext
iv = full_data[:16]
ciphertext = full_data[16:]

# 3. Generate Key sesuai fungsi h(n) di JS: SHA-256 lalu ambil 16 byte pertama
password_seed = "sulawesi"
key = SHA256.new(password_seed.encode()).digest()[:16]

# 4. Dekripsi AES-CBC
cipher = AES.new(key, AES.MODE_CBC, iv=iv)
decrypted_raw = cipher.decrypt(ciphertext)

# 5. Output hasil mentah (hex) jika teks gagal di-decode
print("-" * 30)
try:
    # Coba bersihkan padding PKCS7
    padding_len = decrypted_raw[-1]
    if padding_len < 16:
        flag = decrypted_raw[:-padding_len]
    else:
        flag = decrypted_raw
        
    print(f"FLAG: {flag.decode('utf-8')}")
except Exception:
    print("Gagal decode UTF-8. Hasil mentah (Binary):")
    print(decrypted_raw)
print("-" * 30)