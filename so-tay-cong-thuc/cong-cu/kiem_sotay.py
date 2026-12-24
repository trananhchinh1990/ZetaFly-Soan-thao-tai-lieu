#!/usr/bin/env python3
"""Kiem so tay cong thuc. Dung: python3 -I kiem_sotay.py <thu muc nguon> [main] [noidung.tex] [--nhanh]
Thuong goi qua kiem.py (tu bien dich truoc). --nhanh: chi kiem ma nguon. Doc ma nguon, main.log, main.pdf (da bien dich 3 lan). LOI = phai sua; XEM = nhin lai bang mat."""
import re,sys,subprocess,pathlib
sys.stdout.reconfigure(encoding='utf-8',errors='replace')  # Windows
NH='--nhanh' in sys.argv; A=[a for a in sys.argv[1:] if a!='--nhanh']
D=pathlib.Path(A[0]); J=A[1] if len(A)>1 else 'main'; N=A[2] if len(A)>2 else 'noidung.tex'
loi=xem=0
def bao(muc,ten,cho):
    global loi,xem
    if not cho: return
    if muc=='LOI': loi+=len(cho)
    else: xem+=len(cho)
    print(f'{muc}  {ten}: {len(cho)}  {cho[:8]}')
if not (D/N).is_file(): print(f'LOI  khong co {D/N}: noi dung so tay phai nam trong tep nay'); sys.exit(1)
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
# bang xet dau lam bang bang thuong: mot o chi co -vo cuc, mot o chi co +vo cuc tren cung mot hang
_tran=lambda c: re.sub(r'\\end\{\w+\}|\\[()\[\]]|\$|\\(quad|displaystyle|hline|dau)\b|[\s{}]','',c)
xd=[]
for m in re.finditer(r'\\begin\{(tabularx?|longtable|bang|bangdong|bangdai|array|stthe)\}.*?\\end\{\1\}',s,re.S):
    for h in re.split(r'\\\\|\\stR\b',m[0]):
        o=[_tran(c) for c in re.split(r'(?<!\\)&|\\stO\{[^}]*\}\{\w\}\{\w\}\{\w?\}',h)]
        if any(c in ('-\\infty','−∞') for c in o) and any(c in ('+\\infty','+∞') for c in o): xd.append(s.count('\n',0,m.start())+1); break
bao('LOI','bang xet dau ke bang bang thuong (dung \\stxetdau: ke doc bien -vo cuc va nghiem thanh cac o, sai logic)',xd)
# bia, trang thong tin: con cho trong chua dien, ten lop khong khop
B={t:(D/t).read_text(encoding='utf-8') for t in ('bia.tex','biasau.tex','thongtin.tex') if (D/t).exists()}
bao('XEM','thong tin chua dien',[f'{t}: {x}' for t,x in ((t,x) for t,v in B.items() for x in re.findall(r'\[(?:Người biên soạn \d|số điện thoại|email)\]',v))])
lop={t:sorted(set(re.findall(r'TOÁN\s+(\d+)',v.upper()))) for t,v in B.items()}
if len({x for v in lop.values() for x in v})>1: bao('LOI','ten lop khac nhau giua cac trang bia',[f'{t}: {v}' for t,v in lop.items()])
lg=D/(J+'.log')
if not NH and not (lg.exists() and (D/(J+'.pdf')).exists()): bao('LOI','chua bien dich, nen chua kiem trang (chay kiem.py)',[J])
if NH: lg=D/'khong-co'
if lg.exists():
    L=lg.read_text(errors='replace')
    for t,p in (('loi bien dich',r'^(?:!|\S+\.\w+:\d+:) .*'),('tran le',r'^Overfull.*'),('thieu ki tu',r'^Missing character.*')): bao('LOI',t,re.findall(p,L,re.M))
pdf=D/(J+'.pdf')
if pdf.exists() and not NH:
    R=lambda *a: subprocess.run(a,capture_output=True,text=True).stdout
    n=int(re.search(r'Pages:\s+(\d+)',R('pdfinfo',str(pdf)))[1]); print('So trang:',n)
    if n%2: bao('LOI','so trang le: them trang ghi chu truoc bia sau (biasau.tex tu them)',[n])
    rong=[]; mo=[]; de=[]
    for p in range(1,n):
        x=R('pdftotext','-f',str(p),'-l',str(p),'-bbox-layout',str(pdf),'-')
        H=float(re.search(r'page width="[\d.]+" height="([\d.]+)"',x)[1])
        ln=[(float(a),float(b),' '.join(re.sub('<[^>]+>',' ',t).split())) for a,b,t in re.findall(r'<line [^>]*yMin="([\d.]+)"[^>]*yMax="([\d.]+)">(.*?)</line>',x,re.S)]
        so=[l for l in ln if l[2]==str(p) and l[0]>H-45]
        if so and any(l[1]>so[-1][0]+2 for l in ln if l!=so[-1] and l[0]>H-90): de.append(p)
        ln=sorted(l for l in ln if l[1]<H-30)
        if p>4 and ln:
            cuoi=' '.join(l[2] for l in ln if l[1]>max(x[1] for x in ln)-3)
            if re.match(r'\d+\.\d+(\.\d+)?\s',cuoi) or cuoi.endswith(':'): mo.append((p,cuoi[:30]))
        # khoang trong chan trang (tinh ca hinh): anh xam 40 dpi, bo le va dong so trang
        if 4<p<n-1:
            g=subprocess.run(['pdftoppm','-gray','-r','40','-f',str(p),'-l',str(p),str(pdf)],capture_output=True).stdout
            h=re.match(rb'P5\s+(\d+)\s+(\d+)\s+255\s',g)
            if h:
                w,c=int(h[1]),int(h[2]); d=g[h.end():]; day=int(c*0.945); y=day-1
                while y>0 and min(d[y*w+int(w*.09):y*w+int(w*.91)])>=235: y-=1
                if (day-y)/day>0.10: rong.append((p,f'{(day-y)/day:.0%}'))
    # so trang trong muc luc phai la trang that cua de muc (bo dong dau trang: do la tieu de chay)
    T=R('pdftotext','-layout',str(pdf),'-').split('\f'); ML=[]; lech=[]; thieu=[]; dau=next((i for i,t in enumerate(T) if re.search(r'^\s*Mục lục\s*$',t,re.M)),None)
    if dau is not None:
        cuoi=dau
        for i in range(dau,len(T)):
            m=re.findall(r'^\s*(\d+\.\d+)\s+(\S.*?)[ .]*\.[ .]+\s*(\d+)\s*$',T[i],re.M)
            if i>dau and not m: break
            ML+=m; cuoi=i
        for so,ten,tr in ML:
            that=[i+1 for i,t in enumerate(T) if i>cuoi and re.search(r'^\s*(?:\d+\s+)?'+re.escape(so)+r'(\s{2,}\S|\s'+re.escape(ten[:8])+')','\n'.join(t.split('\n')[1:]),re.M)]
            if not that: thieu.append(so)
            elif int(tr) not in that: lech.append((so,f'muc luc {tr}, that {that[0]}'))
        print(f'Muc luc: {len(ML)} de muc, {len(lech)} lech')
        if not ML: bao('XEM','co trang Muc luc nhung khong doc duoc dong nao',[dau+1])
    bao('LOI','so trang trong muc luc khac trang cua de muc (dung \\muc cua sotay.sty v4.1, bien dich du 3 lan)',lech)
    bao('XEM','khong tim thay de muc cua muc luc trong bai',thieu)
    bao('XEM','de muc hoac cau dan (ket thuc bang dau hai cham) nam cuoi trang',mo)
    bao('XEM','chan trang trong hon 10% (keo noi dung trang sau len)',rong)
    bao('XEM','noi dung cham dong so trang',de)
print(f'KET QUA: {loi} loi, {xem} cho can xem'); sys.exit(1 if loi else 0)
