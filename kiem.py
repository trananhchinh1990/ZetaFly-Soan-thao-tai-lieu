#!/usr/bin/env python3
"""MOT lenh kiem cho moi du an: tu nhan dang loai, kiem ma nguon, bien dich 3 lan, tom tat loi.
Dung: python3 kiem.py <thu muc du an> [--nhanh]      (--nhanh: chi kiem ma nguon, khong bien dich)
      python3 kiem.py --repo                          (sau khi sua repo: tep dung chung, lien ket, bien dich hai mau)
Ma thoat: 0 = dat; 1 = con LOI; 2 = chua kiem duoc bien dich. LOI = phai sua; XEM = nhin lai bang mat."""
import os,re,sys,shutil,subprocess,pathlib
sys.stdout.reconfigure(encoding='utf-8',errors='replace')  # Windows
G=pathlib.Path(__file__).resolve().parent
ds=[a for a in sys.argv[1:] if not a.startswith('--')]; nhanh='--nhanh' in sys.argv
if '--repo' in sys.argv:
    import tempfile
    L=[]; a,b=(G/k/'mau/hang_hinh.sty' for k in ('tai-lieu-hoc-tap','so-tay-cong-thuc'))
    if a.read_bytes()!=b.read_bytes(): L.append('hai ban hang_hinh.sty khac nhau: sua ca hai')
    for f in G.rglob('*.md'):
        for l in re.findall(r'\]\((?!https?:|#)([^)]+)\)',f.read_text(encoding='utf-8')):
            if not (f.parent/l).exists(): L.append(f'{f.relative_to(G)}: lien ket hong {l}')
    with tempfile.TemporaryDirectory() as t:
        for k in ('tai-lieu-hoc-tap','so-tay-cong-thuc'):
            shutil.copytree(G/k/'mau',pathlib.Path(t)/k); r=subprocess.run([sys.executable,str(G/'kiem.py'),str(pathlib.Path(t)/k)],capture_output=True,text=True,encoding='utf-8')
            print(k,'mau:',r.stdout.strip().split('\n')[-1])
            if r.returncode: L.append(f'mau {k} khong dat'); print(r.stdout)
    print('\n'.join('LOI  '+x for x in L) or 'REPO DAT'); sys.exit(1 if L else 0)
if len(ds)!=1: sys.exit(__doc__)
D=pathlib.Path(ds[0]).resolve()
if not (D/'main.tex').is_file(): print(f'LOI  khong co {D}/main.tex'); sys.exit(1)
ma=re.sub(r'(?<!\\)%.*','',(D/'main.tex').read_text(encoding='utf-8'))
if re.search(r'\\documentclass(\[[^\]]*\])?\{zetafly\}',ma): loai='tai-lieu-hoc-tap'
elif re.search(r'\\usepackage(\[[^\]]*\])?\{sotay\}',ma): loai='so-tay-cong-thuc'
elif '\\usepackage{mathdb}' in ma or re.search(r'\\begin\{ex\}\{L\d+\.',ma):
    print('Day la goi MathDB, chua phai tai lieu soan thao: kiem goi bang cong cu cua ZetaFlyer-Mathtools (check_db.py).'); print('Muon dua vao tai lieu: python3 tai-lieu-hoc-tap/cong-cu/nhap_mathdb.py <goi> <du an>'); sys.exit(2)
else: print('LOI  main.tex khong dung lop zetafly, cung khong dung goi sotay'); sys.exit(1)
CC=next((p for p in (G/loai/'cong-cu',G/'cong-cu') if p.is_dir()),None)
if CC is None: print('LOI  khong thay thu muc cong-cu'); sys.exit(1)
hong=0
def chay(tep,*a):
    global hong
    r=subprocess.run([sys.executable,'-I',str(CC/tep),*map(str,a)],capture_output=True,text=True,encoding='utf-8')
    dong=(r.stdout+r.stderr).strip().split('\n'); print(f'--- {tep}'); print('\n'.join(l[:220] for l in dong[:40]))
    if len(dong)>40: print(f'... con {len(dong)-40} dong')
    hong+=r.returncode!=0
def dich(j):
    """bien dich 3 lan; co loi thi dung ngay lan dau. Tra ve True neu sach loi."""
    global hong
    for lan in range(3):
        subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-file-line-error',f'{j}.tex'],cwd=D,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,'max_print_line':'1000'})
        log=(D/f'{j}.log').read_text(encoding='utf-8',errors='replace') if (D/f'{j}.log').exists() else '! khong tao duoc log'
        L=log.split('\n'); loi=[]
        for i,l in enumerate(L):
            if re.match(r'(!|\S+\.\w+:\d+:) ',l):
                cho=next((x.strip() for x in L[i+1:i+8] if re.match(r'l\.\d+ ',x)),'')
                loi.append(f'{l[:110]}  | {cho[-70:]}')
        if loi: break
    loi=list(dict.fromkeys(loi)); thieu=sorted(set(re.findall(r'^Missing character: There is no (\S+)',log,re.M)))
    tran=[(float(a),b) for a,b in re.findall(r'^Overfull \\hbox \(([\d.]+)pt too wide\)(.*)',log,re.M)]
    print(f'--- {j}.tex: {"LOI bien dich" if loi else "bien dich sach"}')
    for l in loi[:8]: print('LOI ',l)
    if len(loi)>8: print(f'... con {len(loi)-8} loi, thuong la loi keo theo: sua loi DAU TIEN roi chay lai')
    if thieu: print('LOI  phong thieu ki tu:',*thieu[:12])
    if tran: print(f'XEM  tran le {len(tran)} cho, nang nhat {max(tran)[0]:.0f}pt{max(tran)[1]}')
    hong+=bool(loi or thieu); return not loi
def chan_trang(j):
    """trang trong nhieu o chan (bo bia, muc luc, trang cuoi): anh xam 20 dpi"""
    g=subprocess.run(['pdftoppm','-gray','-r','20',str(D/f'{j}.pdf')],capture_output=True).stdout; p=0; tr=1; ra=[]
    while p<len(g):
        h=re.match(rb'P5\s+(\d+)\s+(\d+)\s+255\s',g[p:p+40])
        if not h: break
        w,c=int(h[1]),int(h[2]); a=p+h.end(); d=g[a:a+w*c]; p=a+w*c; day=int(c*.93); y=day-1
        while y>0 and min(d[y*w:y*w+w])>=235: y-=1
        if tr>2 and p<len(g) and (day-y)/day>.4: ra.append(f'{tr} ({(day-y)/day:.0%})')
        tr+=1
    if ra: print(f'XEM  {j}.pdf, trang trong nhieu o chan (truoc bai moi thi binh thuong):',', '.join(ra[:20]))
if loai=='tai-lieu-hoc-tap':
    chay('lint_giaodien_v2.2.py',D); chay('kiem_noidung.py',D)
elif nhanh: chay('kiem_sotay.py',D,'--nhanh')
chua=False
if not nhanh:
    if shutil.which('xelatex') is None: chua=True
    elif loai=='tai-lieu-hoc-tap':
        for j in ('main','main_hocsinh'):
            if not (D/f'{j}.tex').exists(): print(f'XEM  khong co {j}.tex'); continue
            if dich(j) and shutil.which('pdftoppm'): chan_trang(j)
        if (D/'main_hocsinh.pdf').exists() and shutil.which('pdftotext'): chay('kiem_noidung.py',D,'--lo-dap-an')
    elif dich('main'): chay('kiem_sotay.py',D)
if chua: print('CHUA BIEN DICH: may khong co xelatex. Bao nguoi dung chay lai lenh nay tren may co TeX Live.')
print('=> '+('CON LOI, chua duoc giao' if hong else 'chua kiem bien dich, chua duoc giao' if chua or nhanh else 'DAT phan may kiem; con phai nhin trang va ra toan'))
sys.exit(1 if hong else 2 if chua or nhanh else 0)
