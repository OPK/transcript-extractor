"""
vtt2txt.py — Convert YouTube .vtt caption files into clean, timestamped plain text.
Merges the rolling duplicate lines YouTube auto-captions produce, using word-overlap
deduplication, and writes one [HH:MM:SS] line per caption segment.

Usage: python3 vtt2txt.py <file-or-glob> [...]
Part of transcript-extractor by Chris Moisis. MIT Licence.
"""
import re, sys, glob, os
def parse(path):
    cues=[]  # (start_sec, text)
    cur_t=None; cur=[]
    for line in open(path, encoding='utf-8', errors='replace'):
        line=line.rstrip('\n')
        m=re.match(r'(\d+):(\d+):(\d+)\.(\d+)\s+-->', line)
        if m:
            if cur_t is not None and cur: cues.append((cur_t,' '.join(cur)))
            cur_t=int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3)); cur=[]
        elif line.strip() and not line.startswith(('WEBVTT','Kind:','Language:')):
            t=re.sub(r'<[^>]+>','',line).strip()
            if t: cur.append(t)
    if cur_t is not None and cur: cues.append((cur_t,' '.join(cur)))
    return cues
def dedupe(cues):
    # word-overlap merge
    out=[]  # (start, text)
    words=[]; start=None
    for t,text in cues:
        w=text.split()
        if not w: continue
        # find max overlap of suffix of words with prefix of w
        ov=0
        for k in range(min(len(words),len(w)),0,-1):
            if words[-k:]==w[:k]: ov=k; break
        new=w[ov:]
        if new:
            if start is None: start=t
            words.extend(new)
            out.append((t,' '.join(new)))
    return out
def ts(s): return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d}"
os.makedirs('/home/hatch/workspace/your_files/fighting-broken-fathers/work/transcripts',exist_ok=True)
for path in sorted(glob.glob('/home/hatch/workspace/your_files/fighting-broken-fathers/work/captions/*.vtt')):
    vid=os.path.basename(path).split('_')[-1].replace('.en.vtt','')
    cues=parse(path)
    segs=dedupe(cues)
    outp=f'/home/hatch/workspace/your_files/fighting-broken-fathers/work/transcripts/yt-{vid}.txt'
    with open(outp,'w') as f:
        # block format: new timestamped paragraph every segment (cue-level)
        for t,text in segs:
            f.write(f"[{ts(t)}] {text}\n")
    print(vid, len(segs), 'segments')
