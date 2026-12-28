"""
extract.py — Print the spoken text of a timestamped transcript between two times.
Reads a transcript in [HH:MM:SS] line format (as produced by vtt2txt.py or a
Whisper transcription) and prints only the text between START and END, so a
single passage can be quoted or checked without opening the whole file.

Usage: python3 extract.py <transcript.txt> <HH:MM:SS start> <HH:MM:SS end>
Part of transcript-extractor by Chris Moisis. MIT Licence.
"""
import sys, re
def secs(t):
    p=t.split(':'); return int(p[0])*3600+int(p[1])*60+int(p[2])
path,a,b=sys.argv[1],secs(sys.argv[2]),secs(sys.argv[3])
for line in open(path,encoding='utf-8',errors='replace'):
    m=re.match(r'\[(\d+:\d+:\d+)\] (.*)',line.rstrip())
    if m and a<=secs(m.group(1))<=b:
        print(m.group(2), end=' ')
print()
