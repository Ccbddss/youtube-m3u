import urllib.request
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

with open("kanallar.txt", "r", encoding="utf-8") as f:
    satirlar = [s.strip() for s in f if s.strip()]

m3u_cikti = ["#EXTM3U"]

for i in range(0, len(satirlar), 2):
    if i + 1 < len(satirlar):
        bilgi = satirlar[i]
        url = satirlar[i + 1]
        try:
            req = urllib.request.Request(url, headers=headers)
            html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8")
            eslesme = re.search(r'"hlsManifestUrl":"(https://[^"]+\.m3u8[^"]*)"', html)
            if eslesme:
                m3u8_linki = eslesme.group(1).replace("\\u0026", "&")
                m3u_cikti.append(bilgi)
                m3u_cikti.append(m3u8_linki)
        except Exception:
            pass

with open("youtube.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(m3u_cikti))
