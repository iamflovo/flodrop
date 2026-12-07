"""Baut aus der App-Fassung (index.html + data/) die Homescreen-Fassung. Aufruf: python3 pwa.py <app-ordner> <ziel>"""
import sys,shutil,re
from pathlib import Path
a,z=map(Path,sys.argv[1:3]);s=(a/'index.html').read_text()
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]*>','<link rel="stylesheet" href="fonts/fonts.css">',s);assert n==1
s=s.replace('</title>','</title>\n<meta name="robots" content="noindex"><meta name="theme-color" content="#ff6a2b"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="FloDrop"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icons/v2-180.png"><link rel="icon" href="icons/v2-192.png">',1)
s=s.replace('</body>','<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(()=>{})</script></body>')
(z/'index.html').write_text(s);shutil.copytree(a/'data',z/'data',dirs_exist_ok=True)
