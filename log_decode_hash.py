import urllib.parse
import re
import sys

def recover_hash(log_file):
    extracted_chars = {}
    
    # Regex ini mencari pola: MID(..., posisi, 1)) != nilai_ascii
    # Sqlmap sering menggunakan '!=' untuk konfirmasi akhir suatu karakter
    regex_pattern = re.compile(r"MID.*?,\s*(\d+)\s*,\s*1\s*\)\s*\)\s*!=\s*(\d+)")

    try:
        with open(log_file, 'r', encoding='utf-8') as file:
            for line in file:
                # Kita hanya fokus pada baris yang mengekstrak user_pass
                if "user_pass" in line:
                    # Log Apache menggunakan URL Encoding (%20, %27, dll), jadi kita decode dulu
                    decoded_line = urllib.parse.unquote(line)
                    
                    # Cari kecocokan pola regex di baris yang sudah di-decode
                    match = regex_pattern.search(decoded_line)
                    
                    if match:
                        posisi = int(match.group(1))
                        nilai_ascii = int(match.group(2))
                        
                        # Simpan karakter berdasarkan posisinya
                        extracted_chars[posisi] = chr(nilai_ascii)
                        
    except FileNotFoundError:
        print(f"File {log_file} tidak ditemukan.")
        return

    # Menyusun ulang string berdasarkan urutan posisi
    if extracted_chars:
        max_pos = max(extracted_chars.keys())
        recovered_string = ""
        
        # Loop dari posisi 1 hingga posisi maksimum
        for i in range(1, max_pos + 1):
            # Jika ada posisi yang terlewat, beri tanda '?'
            recovered_string += extracted_chars.get(i, '?') 
            
        print("[+] Hash berhasil diekstrak:")
        print(recovered_string)
    else:
        print("[-] Tidak ada karakter yang berhasil diekstrak. Cek kembali regex atau format log.")

if __name__ == "__main__":
    # Ganti 'access.log' dengan nama file log yang kamu miliki, 
    # atau biarkan menerima argumen dari terminal
    log_filename = "access.log" if len(sys.argv) < 2 else sys.argv[1]
    recover_hash(log_filename)