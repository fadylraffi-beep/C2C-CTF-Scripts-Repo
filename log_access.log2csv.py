import re
import csv

log_file = 'access.log'
output_csv = 'access_analisis.csv'

# Regex untuk format standar Apache Access Log
# Pola: IP - - [Tanggal] "Request" Status Size "Referer" "UserAgent"
pattern = re.compile(r'(?P<ip>\S+) \S+ \S+ \[(?P<date>.*?)\] "(?P<method>\S+) (?P<url>\S+) \S+" (?P<status>\d+) (?P<size>\S+)')

with open(log_file, 'r') as f, open(output_csv, 'w', newline='') as out:
    writer = csv.writer(out)
    # Header mirip kolom di Wireshark (Source, Time, Info/URL, Status)
    writer.writerow(['Source IP', 'Time', 'Method', 'URL Target', 'Status Code', 'Size'])
    
    for line in f:
        match = pattern.search(line)
        if match:
            writer.writerow([
                match.group('ip'), 
                match.group('date'), 
                match.group('method'), 
                match.group('url'), 
                match.group('status'), 
                match.group('size')
            ])

print(f"Selesai! File '{output_csv}' siap dibuka di Excel.")