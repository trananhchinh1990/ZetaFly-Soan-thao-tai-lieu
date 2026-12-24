#!/usr/bin/env python3
"""Kiem cau hoi va dap an cua du an zetafly; tu ghi parts/dapan.tex (phu luc ban hoc sinh) tu \\True va \\shortans.
Dung: kiem_noidung.py <du an>              kiem, va cap nhat dapan.tex neu tep do la tep tu sinh
      kiem_noidung.py <du an> --ghi-dapan  ghi de dapan.tex (ke ca ban go tay)
      kiem_noidung.py <du an> --lo-dap-an  tim dap an bi lo trong main_hocsinh.pdf"""
import re,sys,subprocess,pathlib,collections
sys.stdout.reconfigure(encoding='utf-8',errors='replace')  # Windows
D=pathlib.Path(sys.argv[1]); DAU='% TEP TU SINH boi kiem_noidung.py: khong sua tay, sua \\True va \\shortans trong cau hoi'
loi=[]; xem=[]
def doc(p): return re.sub(r'(?<!\\)%.*','',p.read_text(encoding='utf-8'))
def nhom(t,i,mo='{',dong='}'):
    """(noi dung, vi tri sau) cua nhom ngoac ke tiep, bo qua khoang trang; khong co thi (None,i)"""
    j=i
    while j<len(t) and t[j].isspace(): j+=1
    if j>=len(t) or t[j]!=mo: return None,i
    d=0; k=j
    while k<len(t):
        if t[k]=='\\': k+=2; continue
        if t[k]==mo: d+=1
        elif t[k]==dong:
            d-=1
            if d==0: return t[j+1:k],k+1
        k+=1
    return None,i
def lay(t,lenh,n):
    m=re.search(r'\\'+lenh+r'(?![A-Za-z])',t)
    if not m: return None
    i=m.end(); ra=[]
    for _ in range(n):
        a,i=nhom(t,i)
        if a is None: return ra
        ra.append(a)
    return ra
main=doc(D/'main.tex'); tep=[x if x.endswith('.tex') else x+'.tex' for x in re.findall(r'\\input\{(parts/[^}]+)\}',main)]
if '--lo-dap-an' in sys.argv:
    t=subprocess.run(['pdftotext','-layout',str(D/'main_hocsinh.pdf'),'-'],capture_output=True,text=True,encoding='utf-8').stdout
    vd=sum(len(re.findall(r'\\loigiaivd(?![A-Za-z])',doc(D/f))) for f in tep if (D/f).exists())
    lg=len(re.findall(r'^\s*Lời giải\s*$',t,re.M)); da=len(re.findall(r'Đáp (?:án|số):|Chọn [A-D]\.',t))
    print(f'Ban hoc sinh: {lg} "Loi giai" ({vd} vi du mau), {da} dong lo dap an')
    if lg>vd or da: print('LOI  ban hoc sinh lo dap an hoac loi giai'); sys.exit(1)
    sys.exit(0)
bai=[]; ma=collections.Counter(); dem=collections.Counter()
def nhommoi(ten,phan=0):
    if not bai: bai.append(['',[]])
    bai[-1][1].append({'ten':ten,'phan':phan,'cau':[],'so':[]})
for f in tep:
    if f in ('parts/bia.tex','parts/dapan.tex'): continue
    if not (D/f).exists(): loi.append(f'main.tex goi {f} nhung khong co tep nay'); continue
    t=doc(D/f); phan=0
    if len(re.findall(r'\\begin\{ex\}',t))!=len(re.findall(r'\\end\{ex\}',t)): loi.append(f'{f}: so \\begin{{ex}} khac so \\end{{ex}}')
    for m in re.finditer(r'\\(mdparttitle|mddang|mdphande|mdnhombt|mdtheoryheading)(?![A-Za-z])|\\begin\{ex\}',t):
        i=m.end(); k=m[1]
        if k:
            o,i=nhom(t,i,'[',']'); a,i=nhom(t,i); a=(a or '').strip()
            if k=='mdparttitle': bai.append([(o or a).strip(),[]]); phan=0
            elif k=='mdphande': phan+=1; nhommoi('',phan)
            elif k=='mddang': nhommoi(a)
            elif k=='mdnhombt': nhommoi(a)
            else: nhommoi('')
            continue
        if not bai or not bai[-1][1]: nhommoi('')
        g=bai[-1][1][-1]; nhan,i=nhom(t,i,'[',']'); c,i=nhom(t,i); c=(c or '').strip(); het=t.find('\\end{ex}',i); th=t[i:het if het>0 else len(t)]
        cho=f"{f.split('/')[-1]}:{t.count(chr(10),0,m.start())+1} {c}"; ma[c]+=1; dem['cau']+=1
        if not c: loi.append(f'{cho}: thieu ma cau')
        q=re.search(r'([A-Z]*\d+)\.(\d+)',nhan or ''); g['so'].append((q[1],int(q[2]),cho) if q else None)
        lg=lay(th,'loigiai',1) or lay(th,'loigiaivd',1); lg=lg[0] if lg else None; da=None
        pa=lay(th,'choice',4); ds=lay(th,'choiceTF',4); tl=lay(th,'shortans',1)
        if pa is not None:
            dem['TN']+=1; d=[x for x,p in zip('ABCD',pa) if '\\True' in p]
            if len(pa)!=4: loi.append(f'{cho}: \\choice can dung 4 phuong an')
            elif len(d)!=1: loi.append(f'{cho}: \\choice phai co dung 1 \\True, dang co {len(d)}')
            else:
                da=d[0]; ch=re.search(r'Chọn\s*(?:đáp án\s*)?(?:\\textbf\{)?\s*([A-D])(?![A-Za-z])',lg or '')
                if ch and ch[1]!=da: loi.append(f'{cho}: \\True o {da} nhung loi giai ghi Chon {ch[1]}')
        elif ds is not None:
            dem['DS']+=1
            if len(ds)!=4: loi.append(f'{cho}: \\choiceTF can dung 4 y')
            else:
                da=''.join('Đ' if '\\True' in p else 'S' for p in ds)
                for y,v in re.findall(r'(?<![A-Za-z])([a-d])\)\s*\}?\s*(?:\\textbf\{)?\s*([Đđ]úng|[Ss]ai)(?!\w)',lg or ''):
                    if ('Đ' if v.lower()=='đúng' else 'S')!=da['abcd'.index(y)]: loi.append(f'{cho}: y {y}) \\True khong khop loi giai ({v})')
        elif tl: dem['TLN']+=1; da=tl[0].strip()
        elif g['phan']==3: loi.append(f'{cho}: cau tra loi ngan thieu \\shortans')
        else: dem['TL']+=1
        if tl:
            ch=re.search(r'Đáp số:\s*([^.}]+)',lg or ''); goc=lambda s: re.sub(r'[\s${}\\(),;]|\\[,;]','',s).replace(',','')
            if ch and goc(ch[1])!=goc(tl[0]): xem.append(f'{cho}: \\shortans "{tl[0]}" khac "Dap so: {ch[1].strip()}"')
        if lg is None or not lg.strip(): xem.append(f'{cho}: chua co loi giai')
        g['cau'].append((nhan,da))
for c,n in ma.items():
    if n>1 and c: loi.append(f'ma cau {c} dung {n} lan')
for ten,gs in bai:
    for g in gs:
        s=[x for x in g['so'] if x]; dg=re.match(r'Dạng\s+(\d+)',g['ten'])
        for a,b in zip(s,s[1:]):
            if a[:2]==b[:2]: loi.append(f'{b[2]}: trung so cau {b[0]}.{b[1]}')
            elif a[0]==b[0] and b[1]!=a[1]+1: xem.append(f'{b[2]}: so cau nhay tu {a[1]} sang {b[1]}')
        if dg and s and re.sub(r'\D','',s[0][0])!=dg[1]: xem.append(f"{s[0][2]}: dang {dg[1]} nhung cau danh so {s[0][0]}.x")
# ---- phu luc dap an ----
def bang(o):
    ra=[]; hang=[]; rong=0
    for a,b in o:
        w=.45+.21*max(len(a),len(re.sub(r'\\[A-Za-z]+|[{}$\\()]','',b)))
        if hang and rong+w>14: ra.append(hang); hang=[]; rong=0
        hang.append((a,b)); rong+=w
    return ra+([hang] if hang else [])
R=[DAU,'\\ifmathdbhidesol','\\mdparttitle{ĐÁP ÁN}']
for ten,gs in bai:
    than=[]; o=[]
    for i,g in enumerate(gs):
        for n,(nh,da) in enumerate(g['cau'],1):
            q=re.search(r'[A-Z]*\d+(?:\.\d+)?',nh or '')
            if da: o.append((q[0] if q else f"{['','I','II','III','IV'][min(g['phan'],4)]}.{n}".lstrip('.'),da))
        if not o or (not g['ten'] and i+1<len(gs) and not gs[i+1]['ten']): continue   # cac phan I, II, III cua de: chung bang
        d=re.match(r'Dạng\s+\d+',g['ten'])
        if d or g['ten']: than.append('\\mdmuccon{'+(d[0] if d else g['ten'])+'}')
        for h in bang(o):
            than+=['\\begin{mdbang}{l'+'c'*len(h)+'}','\\textbf{Câu} & '+' & '.join(a for a,_ in h)+' \\\\','\\textbf{Đáp án} & '+' & '.join(b for _,b in h)+' \\\\','\\end{mdbang}']
        o=[]
    if than: R+=['\\mdsubtheory{'+re.sub(r'\s*\\\\\s*',' ',ten)+'}']*bool(ten)+than
moi='\n'.join(R+['\\fi',''])
p=D/'parts/dapan.tex'
if '--ghi-dapan' in sys.argv or 'parts/dapan.tex' in tep:
    cu=p.read_text(encoding='utf-8') if p.exists() else ''
    if '--ghi-dapan' in sys.argv or not cu or cu.startswith(DAU):
        if cu!=moi: p.write_text(moi,encoding='utf-8'); print('da cap nhat parts/dapan.tex')
    else: xem.append('parts/dapan.tex go tay, de lech voi \\True: chay kiem_noidung.py <du an> --ghi-dapan de tu sinh')
print(f"So cau: {dem['cau']} (TN {dem['TN']}, DS {dem['DS']}, TLN {dem['TLN']}, tu luan {dem['TL']})")
for n,ds in (('LOI ',loi),('XEM ',xem)):
    for x in ds[:15]: print(n,x)
    if len(ds)>15: print(n,f'... con {len(ds)-15} cho')
sys.exit(1 if loi else 0)
