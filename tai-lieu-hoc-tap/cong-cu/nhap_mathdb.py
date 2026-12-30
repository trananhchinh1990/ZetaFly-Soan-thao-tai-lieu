#!/usr/bin/env python3
r"""Dua goi MathDB (san pham cua ZetaFlyer-Mathtools) vao du an zetafly. Chi doi CU PHAP, khong doi noi dung toan.
Dung: python3 tai-lieu-hoc-tap/cong-cu/nhap_mathdb.py <goi MathDB> <du an> [--ten bai1] [--ghi-de]
Ra: parts/<ten>.tex, hinh vao fig/<ten>/ va media/<ten>/, tu them \input{parts/<ten>} vao hai tep main.
Goi co "Dang n" -> bai theo dang; co PHAN I, II, III -> de on tap (them bang dap an). Ma cau giu nguyen.
Ma thoat 1 khi co LOI (mat cong thuc, mat chu). XEM = cho may khong chac, nguoi soan nhin lai."""
import re,sys,shutil,pathlib,collections
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
A=sys.argv[1:]; ghide='--ghi-de' in A; A=[a for a in A if a!='--ghi-de']; ten='nhap'
if '--ten' in A:
    i=A.index('--ten')
    if i+1>=len(A): sys.exit(__doc__)
    ten=A[i+1]; del A[i:i+2]
if len(A)!=2 or not re.fullmatch(r'[A-Za-z0-9_-]+',ten): sys.exit(__doc__)
G,D=map(pathlib.Path,A)
def dung(s): print('LOI ',s); sys.exit(1)
if not (G/'main.tex').is_file(): dung(f'khong co {G}/main.tex')
if not (D/'main.tex').is_file() or 'zetafly' not in (D/'main.tex').read_text(encoding='utf-8'): dung(f'{D} khong phai du an zetafly (chep tai-lieu-hoc-tap/mau truoc)')
ra=D/'parts'/f'{ten}.tex'
if ra.exists() and not ghide: dung(f'da co {ra}: dat --ten khac, hoac them --ghi-de')
import doc_cau   # ban chep NGUYEN VAN cua ZetaFlyer-Mathtools/doc_cau.py: sua o repo do roi chep sang, khong sua o day
S=doc_cau.mo_goi((G/'main.tex').read_text(encoding='utf-8'))   # goi kieu moi (\mdphuongan, \mdmenhde, \mdchigv) -> nhan nhu goi cu
if '\\begin{document}' not in S or not re.search(r'\\begin\{ex\}\{',S): dung('main.tex khong co ban ghi \\begin{ex}{ma}: khong phai goi MathDB')
loi=[]; xem=[]; bo=collections.Counter()
dau,than=S.split('\\begin{document}',1); than=than.split('\\end{document}')[0]
def dong(t,i):
    """vi tri ngay sau dau } dong nhom mo tai t[i]=='{' ; -1 neu lech"""
    d=0; k=i
    while k<len(t):
        if t[k]=='\\': k+=2; continue
        d+=(t[k]=='{')-(t[k]=='}'); k+=1
        if d==0: return k
    return -1
def can(t):
    d=0; k=0
    while k<len(t):
        if t[k]=='\\': k+=2; continue
        d+=(t[k]=='{')-(t[k]=='}'); k+=1
        if d<0: return False
    return d==0
# ---------- dinh dang ----------
RONG=17.4 # cm, be rong vung chu cua zetafly
def tile(o):
    m=re.search(r'width=([\d.]*)\\(?:line|text)width',o)
    if m: return min(1,float(m[1] or 1))
    m=re.search(r'width=([\d.]+)(cm|mm|pt|in)',o)
    if m: return min(1,float(m[1])*{'cm':1,'mm':.1,'pt':.03515,'in':2.54}[m[2]]/RONG)
    return None
def anh(t,cho):
    def f(m):
        r=tile(m[1] or '')
        if r is None: r=.5; xem.append(f'{cho}: anh {m[2]} khong ghi be rong, tam dat 0.5')
        return f'\\mdhinh[{r:.2g}]{{{m[2]}}}'
    return re.sub(r'\\includegraphics(?:\[([^\]]*)\])?\{([^}]*)\}',f,t)
def bang(t,cho):
    def f(m):
        spec,b=m[1],m[2]; cot=re.sub(r'[|\s]','',spec)
        if not re.fullmatch('[lcr]+',cot) or re.search(r'\\(multicolumn|multirow|cline|diagbox|rowcolor|cellcolor)',b):
            xem.append(f'{cho}: bang co cot dac biet hoac gop o, chua doi: viet lai bang mdbang / mdbangrong'); return m[0]
        b=re.sub(r'\\hline','',b).replace('\\makecell','\\mdo'); b='\n'.join(x.strip() for x in b.split('\n') if x.strip())
        if not b.rstrip().endswith('\\\\'): b=b.rstrip()+' \\\\'
        return f'\\begin{{mdbang}}{{{cot}}}\n{b}\n\\end{{mdbang}}'
    return re.sub(r'(?:\\mdtabbegin\s*)?\\begin\{tabular\}(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}(.*?)\\end\{tabular\}(?:\s*\\mdtabend)?',f,t,flags=re.S)
def giua(t):
    """{\\centering X\\par} -> \\mdgiua{X}; X chi la anh thi de rieng \\mdhinh"""
    i=0
    while True:
        m=re.compile(r'\{\s*\\centering\b\s*').search(t,i)
        if not m: return t
        k=dong(t,m.start())
        if k<0: return t
        x=re.sub(r'\\par\s*$','',t[m.end():k-1].strip()).strip()
        moi=x if re.fullmatch(r'(?:\\mdhinh(?:\[[^\]]*\])?\{[^}]*\}\s*)+',x) or '\\begin{mdbang}' in x else f'\\mdgiua{{{x}}}'
        t=t[:m.start()]+moi+t[k:]; i=m.start()+1
def sach(t,cho):
    t=re.sub(r'^%\[(?!source_issue).*\n?','',t,flags=re.M)
    t=bang(t,cho); t=anh(t,cho); t=giua(t)
    t=re.sub(r'\\noindent\s*(?:\\hspace\*?\{[^}]*\}\s*)?(\\input\{[^}]*\})',r'\\mdgiua{\1}',t)
    t=re.sub(r'^\s*\\hfill\s*\\textit\{\s*\}\s*$','',t,flags=re.M)
    for c in re.findall(r'\\(?:noindent|smallskip|medskip|bigskip|hfill|centering|newpage|pagebreak)\b|\\(?:vspace|hspace)\*?\{[^}]*\}',t): bo[re.match(r'\\[a-z]+',c)[0]]+=1
    t=re.sub(r'\\(?:noindent|smallskip|medskip|bigskip|hfill|centering|newpage|pagebreak)\b ?|\\(?:vspace|hspace)\*?\{[^}]*\}','',t)
    t=re.sub(r'\\begin\{mdbkhung\}(?:\[([^\]]*)\])?',lambda m:f'\\begin{{mdkhungpp}}{{{m[1] or ""}}}',t).replace('\\end{mdbkhung}','\\end{mdkhungpp}')
    t=re.sub(r'(?<!\\)~',' ',t).replace('\\(\\)','')
    t=re.sub(r'\b(fig|media)/(?=[^\s{}]+\})',rf'\1/{ten}/',t)
    return re.sub(r'\n{3,}','\n\n',t).strip()
MUC={'NB':'1','TH':'2','VD':'3','VDC':'4'}
def muc(t):
    """tach nhan muc do dung dau de: [1], [Mức độ 2], (Mức độ 3), [MĐ 2], [NB]"""
    m=re.match(r'\s*(?:\\textbf\{)?(?:\[\s*(?:(?:[Mm]ức độ|MĐ|M)\s*)?([1-4]|NB|TH|VDC?)\s*\]|\(\s*(?:[Mm]ức độ|MĐ)\s*([1-4])\s*\))\s*(\})?\s*',t)
    if not m or (m[0].lstrip().startswith('\\textbf{') and not m[3]): return None,t
    x=m[1] or m[2]; return MUC.get(x,x),t[m.end():]
NPA=re.compile(r'(\\underline\{\\textbf\{([A-D])\.?\}\}|\\textbf\{\\underline\{([A-D])\}\.?\}|\\textbf\{([A-D])(?:\.\}|\}(?=\\textbf\{\.\})))(?:\\textbf\{\.\})?\.?[~ ]*')
def phuongan(t):
    """(de, [4 phuong an], chu duoc gach chan) hoac None"""
    m=re.search(r'\\choice(?![A-Za-z])',t)
    if m:
        i=m.end(); a=[]
        for _ in range(4):
            while i<len(t) and t[i].isspace(): i+=1
            k=dong(t,i) if i<len(t) and t[i]=='{' else -1
            if k<0: return None
            a.append(t[i+1:k-1]); i=k
        g=[]; b=[]
        for x in a:
            n=NPA.match(x.strip())
            if not n: return None
            g+=[n[2] or n[3]] if (n[2] or n[3]) else []; b.append(x.strip()[n.end():])
        return t[:m.start()],b,g,t[i:].strip()
    N=list(NPA.finditer(t)); chu=lambda n:n[2] or n[3] or n[4]
    for s in range(len(N)-4,-1,-1):
        if [chu(n) for n in N[s:s+4]]==list('ABCD'):
            q=N[s:s+4]; moc=[n.start() for n in q[1:]]+[N[s+4].start() if s+4<len(N) else len(t)]
            b=[t[n.end():e] for n,e in zip(q,moc)]; d,_,du=b[3].partition('\n\n'); b[3]=d
            return t[:q[0].start()],b,[n[2] or n[3] for n in q if n[2] or n[3]],du.strip()
def bonkhoang(x):
    """bo khoang trong cuoi va gach chan sot lai trong phuong an / y (lo dap an)"""
    x=re.sub(r'(?:\s|\\quad|\\qquad|\\\\)+$','',x.strip()); i=0
    while True:
        m=re.compile(r'\\(?:underline|uline)\{').search(x,i)
        if not m: return x
        k=dong(x,m.end()-1)
        if k<0 or x[:m.start()].count('\\(')>x[:m.start()].count('\\)'): i=m.end(); continue   # gach chan trong cong thuc: giu
        x=x[:m.start()]+x[m.end():k-1]+x[k:]; bo['\\underline trong phuong an']+=1
NY=r'(?:\\underline\{\\textbf\{([a-h])\}\}\\textbf\{\s*\)|\\textbf\{\s*\\underline\{([a-h])\}\s*\)|(?P<u>\\underline\{)?\\textbf\{\s*([a-h])\s*\))\s*((?:\[[^\]]*\])?)\s*\}(?(u)\})\s*'
def ydungsai(t):
    """(de, [4 y], cac y duoc gach chan, nhan dau). Nhan a-d; nguon danh e-h thi doi ve a-d"""
    chu=lambda m:m[1] or m[2] or m[4]
    for mau in (r'(?:(?<=\n)|^)\s*'+NY,NY):
        N=list(re.finditer(mau,t))
        if len(N)==4 and ''.join(map(chu,N)) in ('abcd','efgh'): break
    else: return None
    b=[]
    for m,e in zip(N,[m.start() for m in N[1:]]+[len(t)]):
        x=bonkhoang(t[m.end():e]); k=muc(m[5])[0] if m[5] else None
        if not m[5]: k,x=muc(x)
        b.append((f'\\mdthe{{Mức độ {k}}}' if k else '')+re.sub(r'\n\s*\n\s*\.$','',x))
    return t[:N[0].start()],b,['abcd'['abcdefgh'.index(chu(m))%4] for m in N if m[1] or m[2] or m['u']],chu(N[0])
def dapso(a):
    a=a.strip().rstrip('.')
    if re.search(r'\\\(|\$',a) or re.search(r'[À-ỹđĐ]{1}\w*\s+\w{2,}',re.sub(r'\\[A-Za-z]+','',a)): return a
    return '\\('+re.sub(r'(?<=\d),(?=\d)','{,}',a)+'\\)'
# ---------- doi chieu: khong duoc mat cong thuc, mat chu ----------
def congthuc(t):
    t=t.replace('\\(\\)','')
    return collections.Counter(re.sub(r'\s|~|\{,\}','',x) for x in re.findall(r'\\\((.+?)\\\)|\\\[(.+?)\\\]|\\begin\{align\*\}(.+?)\\end\{align\*\}',t,re.S) for x in x if x)
def chu(t):
    t=re.sub(r'\\\(.+?\\\)|\\\[.+?\\\]|%\[.*|\\begin\{(?:tabular|mdbang|mdkhungpp|mdbkhung)\}(?:\[[^\]]*\]|\{[^}]*\})*|\\(?:begin|end|input|includegraphics|vspace|hspace)\*?(?:\[[^\]]*\])?\{[^}]*\}|\\mdhinh\[[^\]]*\]\{[^}]*\}|\\mucdo\{\w+\}',' ',t,flags=re.S)
    return collections.Counter(w.lower() for w in re.findall(r'[^\W\d_]{2,}',re.sub(r'\\[A-Za-z]+',' ',t)))
def sosanh(cho,a,b):
    for ten_,f in (('cong thuc',congthuc),('chu',chu)):
        t=f(a)-f(b)
        if t: loi.append(f'{cho}: mat {sum(t.values())} {ten_}: {list(t)[:4]}')
# ---------- cat goi thanh khoi ----------
KHOI=re.compile(r'\\begin\{(ex|lythuyet)\}\{([^}]*)\}(.*?)\\end\{\1\}',re.S); ds=[]; vt=0
for m in KHOI.finditer(than):
    ds.append(('chu','',than[vt:m.start()])); ds.append((m[1],m[2],m[3])); vt=m.end()
ds.append(('chu','',than[vt:]))
tua=re.compile(r'^\s*\\textbf\{\s*(Dạng|DẠNG)\s*(\d+)\s*[-.:–]*\s*',re.M); tuaphan=re.compile(r'^\s*\\textbf\{\s*PHẦN\s+([IVX]+)\b',re.M)
ngoai='\n'.join(x[2] for x in ds if x[0]=='chu'); PH=tuaphan.findall(ngoai); kieu='dang' if tua.search(ngoai) else 'de' if PH[:1]==['I'] and PH==['I','II','III','IV'][:len(PH)] else 'thuong'
R=[]; tieude=False; D_n=0; so=0; phan=0; dem=collections.Counter(); hoa=lambda s:''.join(x if i%2 else x.upper() for i,x in enumerate(re.split(r'(\\\(.*?\\\)|\\[A-Za-z]+)',s)))
def mokhoi():
    global tieude,D_n
    if not tieude: R.append('\\mdparttitle{'+('ĐỀ ÔN TẬP' if kieu=='de' else 'BÀI TẬP')+'}'); tieude=True; xem.append('goi khong co tieu de: dat lai \\mdparttitle o dau tep')
for loai,ma,t in ds:
    if loai=='chu':
        for doan in re.split(r'\n\s*\n',re.sub(r'^%.*\n?','',t,flags=re.M)):
            doan=doan.strip()
            if not doan: continue
            m=tua.match(doan)
            if m:
                mokhoi(); k=dong(doan,doan.index('{')); x=re.sub(r'\s+',' ',doan[m.end():k-1]).strip().rstrip('.'); D_n=int(m[2]); so=0
                R.append(f'\\Needspace{{12\\baselineskip}}\n\\mddang{{Dạng {D_n}. {x}}}{{DẠNG {D_n}. {hoa(x)}}}')
                if doan[k:].strip(' .'): R.append(sach(doan[k:],'dau dang'))
                continue
            m=tuaphan.match(doan)
            if m:
                mokhoi(); k=dong(doan,doan.index('{')); x=re.sub(r'\s+',' ',doan[doan.index('{')+1:k-1]).strip(); y=doan[k:].strip(' .\n')
                if kieu=='de':
                    phan+=1; d,_,g=x.partition('.'); R.append(f'\\mdphande{{{d}.}}{{{" ".join(sach(z,"phan").rstrip(".")+"." for z in (g.strip(" ."),y) if z)}}}')
                else: R.append(f'\\mdmucgv{{{x}}}'); R+= [sach(y,'phan')] if y else []
                continue
            m=re.fullmatch(r'\{\s*\\centering\s*\\textbf\{(.*)\}\s*\\par\s*\}',doan,re.S)
            if m and not tieude: R.append(f'\\mdparttitle{{{sach(m[1],"tieu de")}}}'); tieude=True; continue
            mokhoi(); R.append(sach(doan,'giua cac cau')); xem.append(f'chu nam ngoai cau hoi, da giu nguyen: "{doan[:50]}"')
        continue
    mokhoi(); goc=t
    if loai=='lythuyet': x=sach(t,ma); sosanh(ma,goc,x); R.append(f'\\begin{{lythuyet}}{{{ma}}}\n{x}\n\\end{{lythuyet}}'); continue
    meta=dict(re.findall(r'^%\[([a-z_]+): (.*)\]\s*$',t,re.M)); bode=''
    if 'source_issue' in meta: xem.append(f'{ma}: Mathtools con de ngo: {meta["source_issue"][:90]}')
    m=re.search(r'\\begin\{loigiai\}(.*?)\\end\{loigiai\}',t,re.S); lg=m[1] if m else ''; de=t[:m.start()]+t[m.end():] if m else t
    lg=re.sub(r'^\s*\{\\centering\s*\\textbf\{Lời giải\.?\}\s*\\par\}\s*','',lg)
    de=re.sub(r'^%\[.*\n?','',de,flags=re.M).strip(); de=re.sub(r'^\\textbf\{(?:Câu|Bài|Ví dụ)[~ ]*[\w.]*\}\s*(?:\\quad)?\s*','',de)
    mm,de=muc(de); m=re.match(r'\\textit\{\(([^{}()]*(?:sgk|SGK|SBT|sbt)[^{}()]*)\)\}\s*',de); sgk=''
    if m: sgk=f'\\mdthe{{{m[1]}}}'; de=de[m.end():]
    hoi=meta.get('question_type',''); da=meta.get('answer','').strip(); pa=ds4=None; cuoi=''
    kd=re.sub(r'\d+$','',ma.split('.')[-1])
    if hoi=='trac_nghiem_4pa' or (not hoi and kd=='TN'):
        pa=phuongan(de); dem['TN']+=1
        if not pa: loi.append(f'{ma}: khong tach duoc bon phuong an, giu nguyen van')
        else:
            de0,b,g,du=pa; b=[bonkhoang(x) for x in b]
            if not da and len(g)==1: da=g[0]
            if len(g)==1 and da and g[0]!=da: loi.append(f'{ma}: goc gach chan {g[0]} nhung metadata ghi {da}')
            if not re.fullmatch('[A-D]',da): loi.append(f'{ma}: goi chua co dap an, them \\True bang tay'); da=''
            if not all(map(can,[de0]+b)): loi.append(f'{ma}: phuong an lech ngoac sau khi tach')
            if du: de0+='\n\n'+du; xem.append(f'{ma}: phan sau phuong an D da chuyen len de')
            de=de0; cuoi='\n\\choice\n'+'\n'.join('{'+('\\True ' if c==da else '')+sach(x,ma)+'}' for c,x in zip('ABCD',b))
    elif hoi=='dung_sai' or (not hoi and kd=='DS'):
        ds4=ydungsai(de); dem['DS']+=1; v=re.findall(r'([a-d])\)\s*(Đ|S)\b',da)
        if not ds4: loi.append(f'{ma}: khong tach duoc bon y a), b), c), d), giu nguyen van')
        else:
            if [x for x,_ in v]!=list('abcd'): loi.append(f'{ma}: goi chua du dap an bon y, dang co "{da}"'); v=[(c,'S') for c in 'abcd']
            de,b,g,y0=ds4
            if not all(map(can,[de]+b)): loi.append(f'{ma}: y a)-d) lech ngoac sau khi tach')
            if g and ''.join(g)!=''.join(c for c,y in v if y=='Đ'): xem.append(f'{ma}: goc gach chan y {", ".join(g)} nhung metadata ghi {da}')
            if y0=='e':
                xem.append(f'{ma}: nguon danh nhan e), f), g), h); da doi ve a), b), c), d)')
                lg=re.sub(r'(\\textbf\{\s*)([e-h])(\s*\))',lambda m:m[1]+'abcd'['efgh'.index(m[2])]+m[3],lg)
            cuoi='\n\\choiceTF\n'+'\n'.join('{'+('\\True ' if y=='Đ' else '')+sach(x,ma)+'}' for (_,y),x in zip(v,b))
            # bang chi ghi dap an trong loi giai -> mot dong chu
            def bangda(m):
                o=[re.sub(r'\\textbf\{|\}','',x).strip() for x in re.split(r'\\\\|&',re.sub(r'\\hline','',m[1]))]; o=[x for x in o if x and not re.fullmatch(r'Câu\s*[\d.]+|[a-d]\)?|Đáp án',x)]
                y=[re.sub(r'^[a-d]\)\s*','',x) for x in o]
                if len(y)!=4 or not all(re.fullmatch(r'Đ|S|Đúng|Sai',x) for x in y): return m[0]
                if [x[0] for x in y]!=[z for _,z in v]: xem.append(f'{ma}: bang dap an trong loi giai ({"".join(x[0] for x in y)}) khac metadata ({"".join(z for _,z in v)})'); return m[0]
                return '\\textbf{Đáp án:} '+'; '.join(f"{c}) {'đúng' if x[0]=='Đ' else 'sai'}" for c,x in zip('abcd',y))+'.'
            lg=re.sub(r'(?:\\mdtabbegin\s*)?\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}(?:\s*\\mdtabend)?',bangda,lg,flags=re.S)
    elif hoi=='tra_loi_ngan' or (not hoi and kd=='TLN'):
        dem['TLN']+=1
        m=re.search(r'\n\s*\n\s*(?:\\text(?:it|bf)\{)*\s*(?:Đáp án|Đáp số|ĐS|KQ)\s*:?.*?(?=\n\s*\n|\Z)',de,re.S)
        if m: bode=m[0]; de=de[:m.start()]+de[m.end():]
        if da: cuoi=f'\n\\shortans{{{dapso(da)}}}'
        else: loi.append(f'{ma}: goi chua co dap so, them \\shortans bang tay')
    else: dem['tu luan']+=1
    so+=1; vd=kd=='VD' and kieu!='de'
    nhan=f"[{'Ví dụ' if vd else 'Câu'} {D_n}.{so}.]" if kieu=='dang' and D_n else ''
    x=sach(de,ma); mucx=''
    if mm and kieu=='de': mucx=f"\n\\mucdo{{{['NB','TH','VD','VD'][int(mm)-1]}}}"
    elif mm: x=f'\\mdthe{{Mức độ {mm}}}'+sgk+x
    if sgk and not (mm and kieu!='de'): x=sgk+x
    l=sach(lg,ma); k=f'\\begin{{ex}}{nhan}{{{ma}}}\n{x}{cuoi}{mucx}'+(f"\n\\loigiai{'vd' if vd else ''}{{{l}}}" if l else '')+'\n\\end{ex}'
    if not can(k): loi.append(f'{ma}: lech ngoac sau khi doi')
    # doi chieu voi phan goc (tru nhan, dong "Dap an:" da chuyen vao \shortans)
    g2=re.sub(r'^\s*\\textbf\{(?:Câu|Bài|Ví dụ)[^}]*\}|\\textbf\{Lời giải\.?\}|\[?(?:Mức độ|MĐ)\s*\d\]?','',re.sub(r'^%\[.*\n?','',goc,flags=re.M),flags=re.M)
    if bode: g2=g2.replace(bode.strip(),'')
    g2=re.sub(r'\\begin\{tabular\}\{\|l\|\}\s*\\hline\s*(?:\\textbf\{)?Câu.*?\\end\{tabular\}','',g2,flags=re.S) if '\\textbf{Đáp án:} a)' in l else g2
    sosanh(ma,g2,k); R.append(k)
if kieu=='de': R.append('\\bangdapantudong')
if kieu=='de' and len(PH)<3: xem.append(f'de chi co {len(PH)} phan: xem lai \\bangdapantudong')
ra.parent.mkdir(exist_ok=True); van='\n\n'.join(x for x in R if x)+'\n'; ra.write_text(van,encoding='utf-8')
# ---------- hinh ----------
n=0; viec=set(re.findall(r'(?:\\input|\\mdhinh(?:\[[^\]]*\])?)\{((?:fig|media)/[^}]*)\}',van)); xong=set()
while viec-xong:
    p=sorted(viec-xong)[0]; xong.add(p); g=p.replace(f'/{ten}/','/',1); c=[q for q in ([G/g] if pathlib.Path(g).suffix else [G/(g+e) for e in ('.tex','.pdf','.png','.jpg')]) if q.is_file()]
    if not c: loi.append(f'thieu tep hinh {g} trong goi'); continue
    q=c[0]; o=D/pathlib.Path(p).parent/q.name; o.parent.mkdir(parents=True,exist_ok=True); n+=1
    if q.suffix=='.tex':
        v=re.sub(r'\b(fig|media)/(?=[^\s{}]+\})',rf'\1/{ten}/',q.read_text(encoding='utf-8')); o.write_text(v,encoding='utf-8'); viec|=set(re.findall(r'\{((?:fig|media)/[^}]*)\}',v))
    else: shutil.copy(q,o)
for f in ('main.tex','main_hocsinh.tex'):
    if not (D/f).is_file(): continue
    s=(D/f).read_text(encoding='utf-8'); l=f'\\input{{parts/{ten}}}'
    if l in s: continue
    moc='\\input{parts/dapan}' if '\\input{parts/dapan}' in s else '\\end{document}'; (D/f).write_text(s.replace(moc,l+'\n'+moc,1),encoding='utf-8')
print(f"Kieu: {kieu}. Da nhap {sum(dem.values())} cau ({', '.join(f'{k} {v}' for k,v in dem.items())}), {n} hinh -> parts/{ten}.tex")
if bo: print('Da bo lenh dan trang:',', '.join(f'{k} x{v}' for k,v in bo.items()))
for k,d in (('LOI ',loi),('XEM ',xem)):
    for x in d[:20]: print(k,x)
    if len(d)>20: print(k,f'... con {len(d)-20} cho')
print('Tiep theo: python3 kiem.py',D); sys.exit(1 if loi else 0)
