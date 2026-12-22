#!/usr/bin/env python3
"""Kiem so tay cong thuc. Dung: python3 -I kiem_sotay.py <thu muc nguon> [main] [noidung.tex]
Doc ma nguon, main.log, main.pdf (da bien dich 3 lan). LOI = phai sua; XEM = nhin lai bang mat."""
import re,sys,subprocess,pathlib
D=pathlib.Path(sys.argv[1]); J=sys.argv[2] if len(sys.argv)>2 else 'main'; N=sys.argv[3] if len(sys.argv)>3 else 'noidung.tex'
loi=xem=0
def bao(muc,ten,cho):
    global loi,xem
    if not cho: return
    if muc=='LOI': loi+=len(cho)
    else: xem+=len(cho)
    print(f'{muc}  {ten}: {len(cho)}  {cho[:8]}')
s=(D/N).read_text(encoding='utf-8')
def tim(p): return [s.count('\n',0,m.start())+1 for m in re.finditer(p,s,re.M)]
QT=[('LOI','ep ngat trang (chi \\clearpage dau tep)',r'\\(newpage|pagebreak)\b'),
('LOI','co bang/cong thuc bang \\resizebox',r'\\resizebox'),
('LOI','danh sach itemize/enumerate (dung \\y, \\yy, \\yn)',r'\\begin\{(itemize|enumerate)\}'),
('LOI','gach ngang dau dong',r'^\s*(-|–|—|--)\s'),
('LOI','dau cham lam phep nhan (S.ABCD la ten hinh, khong tinh)',r'\\text\{\.\s*(sin|cos|tan|cot|ln|log)|\\text\{\.\}\s*(?:\\,)*\s*(?:[a-z(]|\\(?:sin|cos|tan|cot|ln|log|frac|sqrt)\b)'),
('LOI','dau do viet bang so 0 mu',r'\\textsuperscript\{0\}|\^\{?0\}?\\text\{ ?(C|rad)'),
('LOI','khoang dong cong thuc go so pt (dung \\stdongthap, \\stdongcao)',r'\\\\\[[0-9.]+(pt|mm|em|ex)\]'),
('LOI','dieu kien mo ho 0<a,b khac 1',r'0<a,\s*(\\,)*\s*b\\ne ?1'),
('XEM','goi khoang trong bang \\vspace',r'\\vspace\*?\{'),
('XEM','khoang trang chen tay \\,\\,',r'\\,\s*\\,'),
('XEM','\\includegraphics truc tiep (dung \\stanh, \\hinhphai)',r'\\includegraphics'),
('XEM','doi co chu tai cho (chi cho phep trong bang, chu thich hinh)',r'\\(tiny|scriptsize|footnotesize|small|large|Large)\b'),
('XEM','\\Needspace dat tay',r'\\[Nn]eedspace\*?\{'),
('XEM','\\enlargethispage',r'\\enlargethispage')]
for m,t,p in QT: bao(m,t,tim(p))
lg=D/(J+'.log')
if lg.exists():
    L=lg.read_text(errors='replace')
    for t,p in (('loi bien dich',r'^!.*'),('tran le',r'^Overfull.*'),('thieu ki tu',r'^Missing character.*')): bao('LOI',t,re.findall(p,L,re.M))
pdf=D/(J+'.pdf')
if pdf.exists():
    R=lambda *a: subprocess.run(a,capture_output=True,text=True).stdout
    n=int(re.search(r'Pages:\s+(\d+)',R('pdfinfo',str(pdf)))[1]); print('So trang:',n)
    if n%4: bao('LOI','so trang khong chia het cho 4',[n])
    rong=[]; mo=[]
    for p in range(1,n):
        x=R('pdftotext','-f',str(p),'-l',str(p),'-bbox-layout',str(pdf),'-')
        H=float(re.search(r'page width="[\d.]+" height="([\d.]+)"',x)[1])
        ln=[(float(a),float(b),re.sub('<[^>]+>|\\s+',' ',t).strip()) for a,b,t in re.findall(r'<line [^>]*yMin="([\d.]+)"[^>]*yMax="([\d.]+)">(.*?)</line>',x,re.S)]
        ln=sorted(l for l in ln if l[1]<H-30)
        if p>4 and ln and re.match(r'\d+\.\d+(\.\d+)?\s',ln[-1][2]): mo.append((p,ln[-1][2][:30]))
    bao('XEM','de muc nam cuoi trang',mo)
print(f'KET QUA: {loi} loi, {xem} cho can xem'); sys.exit(1 if loi else 0)
