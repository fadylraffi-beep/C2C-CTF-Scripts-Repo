import struct

# Format: Time(Q, Q), Type(H), Code(H), Value(i) = 24 bytes
fmt = 'QQHHi'
event_size = struct.calcsize(fmt)

# Mapping kode tombol sederhana (Linux Keycodes)
key_map = {
    2: "1", 3: "2", 4: "3", 5: "4", 6: "5", 7: "6", 8: "7", 9: "8", 10: "9", 11: "0",
    16: "q", 17: "w", 18: "e", 19: "r", 20: "t", 21: "y", 22: "u", 23: "i", 24: "o", 25: "p",
    30: "a", 31: "s", 32: "d", 33: "f", 34: "g", 35: "h", 36: "j", 37: "k", 38: "l",
    44: "z", 45: "x", 46: "c", 47: "v", 48: "b", 49: "n", 50: "m",
    28: "[ENTER]\n", 57: " ", 42: "[L_SHIFT]", 14: "[BACKSPACE]",
    # Tambahkan kode lain jika perlu
}

with open('cron.aseng', 'rb') as f:
    while True:
        data = f.read(event_size)
        if not data: break
        
        res = struct.unpack(fmt, data)
        _, _, type, code, value = res
        
        # type 1 = EV_KEY, value 1 = Key Press
        if type == 1 and value == 1:
            key = key_map.get(code, f"<{code}>")
            print(key, end="", flush=True)