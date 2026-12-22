# BUOC 5/5 (v2.2): chuyen tep noi dung sang lop zetafly.cls v2.2 (sau buoc4_cauhoi_v2.2). Dung: buoc5_lop_zetafly_v2.2.py <du_an>
#  ~ -> dau cach; \frac cap ngoai -> \dfrac; anh -> \mdhinh; bang: bo \hline (lop tu ke), \makecell -> \mdo;
#  bang dap an go tay -> \bangdapantudong (+ \mucdo, \shortans); \shortans cho moi cau tra loi ngan; tieu de 2 dong -> [ten muc luc]; bia -> \mdset + \mdbia
import re,sys,pathlib,json
root=pathlib.Path(sys.argv[1]); log=[]; warn=[]
LW=495.07779
def mb(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='{' and s[j-1]!='\\': d+=1
        elif s[j]=='}' and s[j-1]!='\\':
            d-=1
            if d==0: return j+1
    raise ValueError(s[i:i+60])
def frac(s,nested=False,stats=None):
    out=[];i=0
    while i<len(s):
        if s.startswith('\\frac',i) and not s[i+5:i+6].isalpha():
            j=i+5
            while j<len(s) and s[j] in ' ': j+=1
            if j<len(s) and s[j]=='{':
                e1=mb(s,j); k=e1
                while k<len(s) and s[k] in ' ': k+=1
                if k<len(s) and s[k]=='{':
                    e2=mb(s,k)
                    out.append(('\\frac' if nested else '\\dfrac')+'{'+frac(s[j+1:e1-1],True,stats)+'}{'+frac(s[k+1:e2-1],True,stats)+'}')
                    stats[0 if nested else 1]+=1; i=e2; continue
        if s.startswith('\\dfrac',i) and s[i+6:i+7]=='{':
            j=i+6; e1=mb(s,j); k=e1
            if k<len(s) and s[k]=='{':
                e2=mb(s,k); out.append('\\dfrac{'+frac(s[j+1:e1-1],True,stats)+'}{'+frac(s[k+1:e2-1],True,stats)+'}'); i=e2; continue
        if s[i] in '^_' and i+1<len(s) and s[i+1]=='{' and (i==0 or s[i-1]!='\\'):
            e=mb(s,i+1); out.append(s[i]+'{'+frac(s[i+2:e-1],True,stats)+'}'); i=e; continue
        out.append(s[i]); i+=1
    return ''.join(out)
def each_code(s,fn):  # ap fn cho cac doan khong phai comment
    lines=s.split('\n'); return '\n'.join(l if l.lstrip().startswith('%') else fn(l) for l in lines)
def args(s,i,n):
    out=[]
    for _ in range(n):
        while s[i] in ' \n': i+=1
        e=mb(s,i); out.append((i,e,s[i+1:e-1])); i=e
    return out
for p in sorted((root/'parts').glob('*.tex')):
    F=p.stem; s=p.read_text()
    if F=='bia': continue
    n0=len(re.findall(r'(?<!\\)~',re.sub(r'(?m)^\s*%.*$','',s)))
    s=each_code(s,lambda l: re.sub(r'(?<!\\)~',' ',l))
    st=[0,0]; s=frac(s,False,st)
    log.append(f'{F}: ~ -> dau cach x{n0}; \\frac cap ngoai -> \\dfrac x{st[1]}, \\frac long giu nguyen x{st[0]}')
    # anh
    def img(m):
        w=float(m.group(1)); return '\\mdhinh[%.2f]{%s}'%(min(w/LW,1.0),m.group(2))
    s,n1=re.subn(r'\\mdgiua\{\\includegraphics\[width=([\d.]+)pt(?:,valign=t)?\]\{([^}]*)\}\}',img,s)
    s,n2=re.subn(r'\\includegraphics\[width=([\d.]+)pt(?:,valign=t)?\]\{([^}]*)\}',img,s)
    if n1+n2: log.append(f'{F}: anh -> \\mdhinh x{n1+n2}')
    # bang: bo \hline, \makecell
    nh=0
    for env in ['mdbang','mdbangtrong','mdbangrong']:
        out=[];i=0
        while True:
            k=s.find('\\begin{'+env+'}',i)
            if k<0: out.append(s[i:]); break
            e=s.find('\\end{'+env+'}',k); body=s[k:e]
            nh+=body.count('\\hline'); body=re.sub(r'[ \t]*\\hline[ \t]*','',body); body=re.sub(r'\n\s*\n','\n',body)
            body=re.sub(r'\\makecell\[l\]\{',r'\\mdo[l]{',body); body=re.sub(r'\\makecell(\[c\])?\{',r'\\mdo{',body)
            body=re.sub(r'(?m)^(\s*)(\[[^&\n]*?)(\s*(?:&|\\\\))',r'\1{\2}\3',body)  # o bat dau bang '[' -> boc {} (tranh \\[..])
            out.append(s[i:k]+body); i=e
        s=''.join(out)
    if nh: log.append(f'{F}: bo \\hline trong bang x{nh} (vien do theme)')
    # hai bang canh nhau: mdhaicot (tabular) -> \mdhaicot{cot trai}{cot phai}
    def hc(m):
        b=m.group(1); r1=re.match(r'\s*(.*?) & (.*?) \\\\\s*\n',b); rest=b[r1.end():]
        t=[x.group(0) for x in re.finditer(r'\\begin\{mdbangtrong\}.*?\\end\{mdbangtrong\}',rest,re.S)]
        return '\\mdhaicot\n{'+r1.group(1)+'\n'+t[0]+'}\n{'+r1.group(2)+'\n'+t[1]+'}'
    s,n=re.subn(r'\\begin\{mdhaicot\}(.*?)\\end\{mdhaicot\}',hc,s,flags=re.S)
    if n: log.append(f'{F}: khung 2 bang -> \\mdhaicot{{}}{{}} x{n}')
    # tieu de 2 dong -> ten muc luc
    s,n=re.subn(r'\\mdparttitle\{([^{}]*?)\\\\ ([^{}]*?)\}',lambda m:'\\mdparttitle[%s -- %s]{%s\\\\ %s}'%(m.group(1),m.group(2),m.group(1),m.group(2)),s)
    # bang dap an go tay -> tu dong
    if '\\bangdapan{' in s:
        k=s.index('\\bangdapan{'); e=mb(s,k+len('\\bangdapan'))
        key=s[k:e]
        lv=re.search(r'Mức &([^\n]*?)\\\\',key); levels=[x.strip() for x in lv.group(1).split('&')] if lv else []
        p3=key[key.index('Phần III'):]
        tln=[x.strip() for x in re.findall(r'^\d+ & (.*?) \\\\\s*$',p3,re.M)]
        # chen \mucdo vao cau phan I va \shortans vao cau phan III theo thu tu
        parts=re.split(r'(\\mdphande\{)',s[:k]); body=s[:k]
        segs=body.split('\\mdphande{')
        def inject(seg,kind,vals):
            out=[];i=0;q=0
            for m in re.finditer(r'\\begin\{ex\}(?:\[[^\]]*\])?\{[^}]*\}(.*?)\\end\{ex\}',seg,re.S):
                b=m.group(0)
                if kind=='I' and '\\choice' in b and q<len(vals):
                    b=b.replace('\\choice','\\mucdo{%s}\n\\choice'%vals[q],1); q+=1
                elif kind=='III' and q<len(vals):
                    b=b.replace('\\loigiai{','\\shortans{%s}\n\\loigiai{'%vals[q],1); q+=1
                out.append(seg[i:m.start()]+b); i=m.end()
            out.append(seg[i:]); return ''.join(out),q
        segs[1],q1=inject(segs[1],'I',levels); segs[3],q3=inject(segs[3],'III',tln)
        if q1!=len(levels) or q3!=len(tln): warn.append(f'{F}: so muc do/dap so khong khop so cau ({q1}/{len(levels)}, {q3}/{len(tln)})')
        json.dump({'I':re.findall(r'\\textbf\{([A-D])\}',key),'muc':levels,'II':[''.join(r) for r in re.findall(r'^\d+ & (\S+) & (\S+) & (\S+) & (\S+) \\\\',key,re.M)],'III':tln},open(root/f'dapan_cu_{F}.json','w'),ensure_ascii=False)
        s='\\mdphande{'.join(segs)+'\\bangdapantudong'+s[e:]
        log.append(f'{F}: bang dap an go tay -> \\bangdapantudong (+ \\mucdo x{q1}, \\shortans x{q3})')
    # \shortans cho cau tra loi ngan con lai (lay tu metadata)
    def sa(m):
        b=m.group(0)
        if '%[question_type: tra_loi_ngan]' in b and '\\shortans' not in b:
            a=re.search(r'%\[answer: ([^\]]*)\]',b)
            if a: return b.replace('\\loigiai{','\\shortans{%s}\n\\loigiai{'%a.group(1).strip(),1)
        return b
    s2=re.sub(r'\\begin\{ex\}(?:\[[^\]]*\])?\{[^}]*\}.*?\\end\{ex\}',sa,s,flags=re.S)
    n=s2.count('\\shortans')-s.count('\\shortans'); s=s2
    if n: log.append(f'{F}: \\shortans tu metadata x{n}')
    p.write_text(s)
# bia
b=(root/'parts'/'bia.tex').read_text()
sc=b[b.index('\\begin{scope}'):b.index('\\end{scope}')+len('\\end{scope}')]
bia='''% Trang bia: chi khai bao thong so; giao dien trong zetafly.cls (\\mdbia)
\\mdset{
  bia/mon={TOÁN 12},
  bia/chuong={CHƯƠNG III.\\\\[2pt] CÁC SỐ ĐẶC TRƯNG\\\\ ĐO MỨC ĐỘ PHÂN TÁN CỦA\\\\ MẪU SỐ LIỆU GHÉP NHÓM},
  bia/danh-muc={\\textbf{Phần 1.} Khoảng biến thiên, khoảng tứ phân vị\\\\ \\textbf{Phần 2.} Phương sai, độ lệch chuẩn\\\\ Tổng kết chương \\ $\\bullet$ \\ Ôn tập chương \\ $\\bullet$ \\ Đề khảo sát 01 -- 03},
  bia/chan={Lý thuyết \\ $\\bullet$ \\ Ví dụ \\ $\\bullet$ \\ Bài tập \\ $\\bullet$ \\ Đề khảo sát},
}
% Hinh minh hoa rieng cua chuong (TikZ, dat duoi hop tieu de "box")
\\renewcommand{\\mdbiaminhhoa}{%
'''+sc+'''}
\\mdbia
'''
(root/'parts'/'bia.tex').write_text(bia); log.append('bia: -> \\mdset{bia/...} + \\mdbiaminhhoa + \\mdbia')
(root/'qa_v22.txt').write_text('\n'.join(log+['--- CANH BAO ---']+warn)+'\n'); print('\n'.join(log)); print('canh bao:',warn)
