def decode_od_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    final_text = ""
    for line in lines:
        # Lewati kolom pertama (offset/alamat memori)
        parts = line.split()[1:]
        for part in parts:
            try:
                # Konversi octal ke integer
                val = int(part, 8)
                # Ambil byte pertama dan kedua (Little Endian)
                char1 = chr(val & 0xFF)
                char2 = chr((val >> 8) & 0xFF)
                final_text += char1 + char2
            except:
                continue
    return final_text

print(decode_od_file('whatisthis.baboi'))