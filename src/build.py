import os, re
from PIL import Image, ImageDraw
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(base,'src','app.html'),encoding='utf-8').read()
title = re.search(r'<title>.*?</title>', src).group(0)
body = src.replace(title,'')
head = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{title}
<meta name="theme-color" content="#2449D8">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Glicemia">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0}}[hidden]{{display:none!important}}img{{max-width:100%}}</style>
'''
open(os.path.join(base,'index.html'),'w',encoding='utf-8').write(head + '</head>\n<body>\n' + body.replace('<meta name="claude:viewport-fit-sides" content="cover">','') + '\n</body>\n</html>\n')
def icon(n, mask=False):
    im = Image.new('RGBA',(n,n),(0,0,0,0)); d = ImageDraw.Draw(im)
    if mask: d.rectangle([0,0,n,n], fill=(36,73,216,255))
    else: d.rounded_rectangle([0,0,n-1,n-1], radius=int(n*.22), fill=(36,73,216,255))
    s = n*(0.62 if mask else 0.78); cx=n/2; cy=n/2+s*0.06
    r = s*0.28
    d.ellipse([cx-r, cy-r+s*0.08, cx+r, cy+r+s*0.08], fill='white')
    d.polygon([(cx, cy-s*0.38),(cx-r*0.93, cy-r*0.2+s*0.08),(cx+r*0.93, cy-r*0.2+s*0.08)], fill='white')
    im.save(os.path.join(base, f'icon-{n}{"-maskable" if mask else ""}.png'))
icon(192); icon(512); icon(512, True)
