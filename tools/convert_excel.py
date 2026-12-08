#!/usr/bin/env python3
"""Convert the supplied schema (CSV, or XLSX with openpyxl) into offline JS."""
import argparse,csv,json,hashlib,unicodedata,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def norm(s): return unicodedata.normalize('NFC',str(s).strip()).casefold()
def number(v):
    if v is None or str(v).strip() in ('','—','-','N/A'): return None
    if isinstance(v,(int,float)):
        if v<0 or int(v)!=v: raise ValueError(v)
        return int(v)
    s=str(v).strip(); s=re.sub(r'[\s\u00a0\u202f]','',s)
    if re.fullmatch(r'\d{1,3}([.,]\d{3})+',s): s=re.sub('[.,]','',s)
    if not s.isdecimal(): raise ValueError(f'Invalid integer: {v}')
    return int(s)
def load(path):
    if path.suffix.lower()=='.xlsx':
        from openpyxl import load_workbook
        it=load_workbook(path,read_only=True,data_only=True).active.values
        return [dict(zip(next_header,row)) for next_header,rows in [(next(it),it)] for row in rows]
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def convert(rows):
    songs={}; duplicates=0
    for r in rows:
        title=str(r['cancion']).strip(); album=str(r['album_o_coleccion']).strip(); year=int(r['anio']); note=str(r.get('observaciones') or '')
        o=number(r['streams_original']); t=number(r['streams_taylors_version']); c=None if o is None and t is None else (o or 0)+(t or 0)
        if number(r.get('streams_total_seleccion'))!=c: raise ValueError(f'Total mismatch: {title}')
        key=norm(title); ident=hashlib.sha256(key.encode()).hexdigest()[:20]
        ta=album+" (Taylor's Version)" if album in ['Fearless','Red','Speak Now','1989'] else ('Red (Taylor’s Version) – edición especial' if title in ['Eyes Open','Safe & Sound'] else album)
        item=dict(id=ident,title=title,album=album,year=year,albumOriginal=album if o is not None else None,albumTaylorVersion=ta if t is not None else None,streamsOriginal=o,streamsTaylorVersion=t,streamsCombined=c,note=note,date=str(r.get('fecha_datos') or '')[:10])
        if key in songs:
            if songs[key]!=item: raise ValueError(f'Ambiguous duplicate: {title}')
            duplicates+=1; continue
        songs[key]=item
    return list(songs.values()),duplicates
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',nargs='?',type=Path,default=ROOT/'data/source.csv');p.add_argument('--output',type=Path,default=ROOT/'data/songs.js'); a=p.parse_args()
    songs,dups=convert(load(a.source));a.output.write_text('window.SONG_DATA = '+json.dumps(songs,ensure_ascii=False,indent=2)+';\n',encoding='utf-8');print(f'{len(songs)} songs; {dups} exact duplicates removed')
