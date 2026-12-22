# BUOC 4/5 (v2.2): cau hoi cu phap gan ex_test: nhan tu dong, \choice/\True, \choiceTF, \loigiai{}, \bangdapan{}
# Dung: chuyen_cauhoi_v2.1.py <du_an>   (sau chuyen_ngunghia_v2.0). Ghi qa_exsyntax.txt + nhan_nguon.json (de kiem nhan)
import re,sys,pathlib,json
root=pathlib.Path(sys.argv[1]); log=[]; warn=[]; labels=[]
def mb(s,i):
    d=0
    for j in range(i,len(s)):
        c=s[j]
        if c=='\\': continue
        if c=='{' and (j==0 or s[j-1]!='\\'): d+=1
        elif c=='}' and s[j-1]!='\\':
            d-=1
            if d==0: return j+1
    raise ValueError
def nolg_strip_heading(lg):
    pats=[r'^\s*\\mdloigiai\s*',r'^\s*\\textbf\{Lời giải\}\\par\s*',r'^\s*\\textbf\{Lời~giải:?\}\s*',r'^\s*\\underline\{\\textbf\{Giải\}\}\s*',
          r'^\s*\\mdgiua\{\\textbf\{Lời~giải:?\}\}\s*']
    for p in pats:
        m=re.match(p,lg)
        if m: return lg[m.end():],True
    return lg,False
LAB=[(r'^\\textbf\{(Câu|Bài)[~ ](\d+)\.\}(?:\\quad|~| )\s*',None),
     (r'^\\textbf\{V\}\\textbf\{í~dụ~(\d+)\.~\}\s*','vd'),(r'^\\textbf\{Ví~dụ~(\d+)\.~?\}(\\textbf\{\xa0\})?\s*','vd'),
     (r'^\\textbf\{Ví~dụ~\}\\textbf\{(\d+)\.~?\}~?\s*','vd')]
MARK=re.compile(r'(\\underline\{)?\\textbf\{([A-D])(\.?)(~?)\}(\})?(\\textbf\{\.~?\})?')
for p in sorted((root/'parts').glob('*.tex')):
    F=p.stem
    if F=='bia': continue
    s=p.read_text(); out=[]; i=0
    # kieu nhom bai tap tu luan -> [bai]
    s,n=re.subn(r'\\mdnhombt\{(I\. BÀI TẬP TỰ LUẬN)\}',r'\\mdnhombt[bai]{\1}',s)
    s=s.replace('\\textbf{B.~BÀI~TẬP}','\\mdsubtheory{B. BÀI TẬP}')  # muc B -> thanh phan
    for m in re.finditer(r'\\begin\{ex\}\{([^}]*)\}(.*?)\\end\{ex\}',s,re.S):
        rid=m.group(1); b=m.group(2)
        k=b.index('\\begin{loigiai}'); e=b.rindex('\\end{loigiai}')
        body=b[:k]; lg=b[k+len('\\begin{loigiai}'):e]; tail=b[e+len('\\end{loigiai}'):]
        qt=(re.search(r'%\[question_type: (\w+)\]',b) or [None,''])[1]
        ans=(re.search(r'%\[answer: ([^\]]*)\]',b) or [None,''])[1].strip()
        # --- nhan ---
        lines=body.split('\n'); j=next(x for x,l in enumerate(lines) if l.strip() and not l.strip().startswith('%'))
        lab=None
        for pat,kind in LAB:
            mm=re.match(pat,lines[j])
            if mm:
                g=mm.groups(); kd=kind or ('bai' if g[0]=='Bài' else 'cau'); num=g[1] if kind is None else g[0]
                lab=(kd,int(num)); lines[j]=lines[j][mm.end():]; break
        if lab is None:
            mm=re.match(r'^\\textbf\{((?:Câu|Bài)[~ ][^}]*)\}(?:\\quad|~)\s*',lines[j])
            if mm: lab=('rieng',mm.group(1)); lines[j]=lines[j][mm.end():]
        labels.append((F,rid,lab))
        body='\n'.join(lines)
        # --- phuong an trac nghiem ---
        if qt=='trac_nghiem_4pa' and re.fullmatch(r'[A-D]',ans):
            ms=list(MARK.finditer(body)); letters=[x.group(2) for x in ms]
            if letters[-4:]==['A','B','C','D']:
                ms=ms[-4:]; parts=[]
                for t,x in enumerate(ms):
                    end=ms[t+1].start() if t<3 else len(body)
                    txt=body[x.end():end]
                    txt=re.sub(r'(\\quad|\\par|\s)+$','',txt).strip()
                    parts.append(('\\True ' if x.group(2)==ans else '')+txt)
                und=[x.group(2) for x in ms if x.group(1)]
                if und and und!=[ans]: warn.append(f'{F} {rid}: gach chan {und} khac answer {ans}')
                pre=re.sub(r'(\\quad|\\par|\s)+$','',body[:ms[0].start()])
                body=pre+'\n\\choice\n'+''.join('{'+x+'}\n' for x in parts)
            else: warn.append(f'{F} {rid}: khong tach duoc 4 phuong an {letters}')
        # --- nhieu cau trac nghiem trong 1 cau (answer dang 'a)A; b)C') ---
        multi=re.findall(r'([a-z])\)\s*([A-D])',ans)
        if multi and qt!='dung_sai':
            lines2=body.split('\n'); q=0
            for t,l in enumerate(lines2):
                mk=list(MARK.finditer(l))
                if [x.group(2) for x in mk]==['A','B','C','D'] and q<len(multi):
                    opts=[re.sub(r'(\\quad|\s)+$','',l[mk[u].end():(mk[u+1].start() if u<3 else len(l))]).strip() for u in range(4)]
                    a=multi[q][1]; q+=1
                    lines2[t]=l[:mk[0].start()]+'\\choice'+''.join('{'+('\\True ' if 'ABCD'[u]==a else '')+opts[u]+'}' for u in range(4))
            if q==len(multi): body='\n'.join(lines2); log.append(f'{F} {rid}: {q} bo phuong an trong 1 cau -> \\choice')
            else: warn.append(f'{F} {rid}: nhieu bo phuong an, chi tach {q}/{len(multi)}')
        # --- dung/sai ---
        if qt=='dung_sai':
            ms=list(re.finditer(r'(?m)^(?:\\par\s+|\\quad\s*)?(?:\\textbf\{([a-dA-D])[.)]~?\}|([a-d])[.)](?:~|\s))\s*',body))
            am=re.fullmatch(r'\s*a\)\s*([ĐS])\s*b\)\s*([ĐS])\s*c\)\s*([ĐS])\s*d\)\s*([ĐS])\s*',ans)
            ms=[x for x in ms]; lets=[(x.group(1) or x.group(2)).lower() for x in ms]
            if lets[-4:]==['a','b','c','d']:
                ms=ms[-4:]
                if not am: warn.append(f'{F} {rid}: dung_sai chuyen \\choiceTF nhung CHUA co \\True (metadata answer {ans!r} khong chuan)')
                parts=[]
                for t,x in enumerate(ms):
                    end=ms[t+1].start() if t<3 else len(body)
                    parts.append(('\\True ' if am and am.group(t+1)=='Đ' else '')+body[x.end():end].strip())
                body=body[:ms[0].start()].rstrip()+'\n\\choiceTF\n'+''.join('{'+x+'}\n' for x in parts)
            else: warn.append(f'{F} {rid}: dung_sai giu nguyen (nhan {lets}, answer {ans!r})')
        # --- loi giai ---
        lg2,had=nolg_strip_heading(lg.strip('\n'))
        if not had: warn.append(f'{F} {rid}: loi giai nguon khong co tieu de -> nay tu in tieu de')
        newb=body.rstrip()+'\n\\loigiai{\n'+lg2.strip('\n')+'\n}'+tail
        if lab and lab[0]=='rieng': head='\\begin{ex}['+lab[1]+']{'+rid+'}'
        else: head='\\begin{ex}{'+rid+'}'
        out.append((m.start(),m.end(),head+newb+'\\end{ex}'))
    for a,b2,t in reversed(out): s=s[:a]+t+s[b2:]
    # bang dap an
    s,n=re.subn(r'\\begin\{loigiai\}\n(\\mdtieudedapan.*?)\n\\end\{loigiai\}',lambda m:'\\bangdapan{\n'+m.group(1)+'\n}',s,flags=re.S)
    if n: log.append(f'{F}: bang dap an -> \\bangdapan x{n}')
    left=s.count('\\begin{loigiai}')
    if left: warn.append(f'{F}: con {left} moi truong loigiai chua chuyen')
    p.write_text(s); log.append(f'{F}: {len(out)} cau')
(root/'qa_exsyntax.txt').write_text('\n'.join(log+['--- CANH BAO ---']+warn)+'\n')
json.dump(labels,open(root/'nhan_nguon.json','w'),ensure_ascii=False)
print('\n'.join(log)); print(len(warn),'canh bao'); print('\n'.join(warn[:40]))
