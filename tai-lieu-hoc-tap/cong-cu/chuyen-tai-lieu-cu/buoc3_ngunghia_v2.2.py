# BUOC 3/5 (v2.2): chuyen tep noi dung sang lenh ngu nghia (chi doi trinh bay). Dung: buoc3_ngunghia_v2.2.py <du_an>
import re,sys,pathlib
root=pathlib.Path(sys.argv[1]); log=[]
def mb(s,i):
    d=0
    for j in range(i,len(s)):
        if s[j]=='{': d+=1
        elif s[j]=='}':
            d-=1
            if d==0: return j+1
    raise ValueError(s[i:i+80])
def specletters(spec):
    t=spec.replace('|','').strip()
    return t if re.fullmatch(r'[lcr]+',t) else None
def sub(s,pat,rep,what,fl=0):
    s2,n=re.subn(pat,rep,s,flags=fl); 
    if n: log.append(f'{F}: {what} x{n}')
    return s2
for p in sorted((root/'parts').glob('*.tex')):
    F=p.stem
    if F=='bia': continue
    s=p.read_text()
    # 1) bang chuan: {\centering \renewcommand{\arraystretch}{1.3}%\n\begin{tabular}{SPEC} ... \end{tabular}\par}
    out=[];i=0;n1=0;nl=0;skip=0
    pat=re.compile(r'\{\\centering\s*\\renewcommand\{\\arraystretch\}\{[\d.]+\}%?\s*\\begin\{tabular\}\{')
    while True:
        m=pat.search(s,i)
        if not m: out.append(s[i:]); break
        sb=m.end()-1; se=mb(s,sb); spec=s[sb+1:se-1]
        e=s.find('\\end{tabular}',se); post=re.match(r'\\end\{tabular\}\s*\\par\}',s[e:])
        L=specletters(spec)
        if post and L and '|' in spec:
            out.append(s[i:m.start()]+'\\begin{mdbang}{'+L+'}'+s[se:e]+'\\end{mdbang}'); i=e+post.end(); n1+=1
        elif post and L and '|' not in spec:
            out.append(s[i:m.start()]+'\\begin{mdluoi}{%d}'%len(L)+s[se:e]+'\\end{mdluoi}'); i=e+post.end(); nl+=1
        elif post and re.fullmatch(r'\*\{(\d+)\}\{c\}',spec):
            out.append(s[i:m.start()]+'\\begin{mdluoi}{%s}'%re.fullmatch(r'\*\{(\d+)\}\{c\}',spec).group(1)+s[se:e]+'\\end{mdluoi}'); i=e+post.end(); nl+=1
        else:
            out.append(s[i:se]); i=se; skip+=1
    s=''.join(out)
    if n1: log.append(f'{F}: bang -> mdbang x{n1}')
    if nl: log.append(f'{F}: luoi so -> mdluoi x{nl}')
    if skip: log.append(f'{F}: CHUA CHUYEN bang x{skip}')
    # 2) \mdtabbegin ... \mdtabend
    def rep_mdtab(m):
        body=m.group(1); mm=re.match(r'\s*\\begin\{tabular\}\{',body); sb=mm.end()-1; se=mb(body,sb); spec=body[sb+1:se-1]; L=specletters(spec)
        e=body.rfind('\\end{tabular}')
        if not L: return m.group(0)
        return '\\begin{mdbang}{'+L+'}'+body[se:e]+'\\end{mdbang}'
    s=sub(s,r'\\mdtabbegin\s*(\\begin\{tabular\}.*?\\end\{tabular\})\s*\\mdtabend',rep_mdtab,'mdtab -> mdbang',re.S)
    # 3) Loi giai, nhom bai tap, muc con, nguon
    s=sub(s,r'\{\\centering \\textbf\{Lời~giải\}\\par\}|\{\\centering \\textbf\{Lời\}~\\textbf\{giải\}\\par\}',r'\\mdloigiai','Loi giai -> \\mdloigiai')
    s=sub(s,r'\{\\centering \\mdsubtheory\{([^}]*)\}\\par\}',r'\\mdnhombt{\1}','nhom bai tap -> \\mdnhombt')
    s=sub(s,r'^\\textbf\{(\d\. [^}]*)\}\\par\\smallskip$',r'\\mdmuccon{\1}','muc con -> \\mdmuccon',re.M)
    s=sub(s,r'\{\\raggedleft \\textit\{([^{}]*)\}\\par\}',r'\\mdnguon{\1}','nguon -> \\mdnguon')
    s=sub(s,r'^\\hfill (\(Nguồn:.*\))$',r'\\mdnguon{\1}','nguon (hfill) -> \\mdnguon',re.M)
    s=sub(s,r'\\par\\noindent\\adjustbox\{max width=\\linewidth\}\{',r'\\mdvua{','cong thuc vua dong -> \\mdvua')
    s=sub(s,r'^\\textbf\{(PHẦN [IV]+\.[^}]*)\} \\textit\{([^}]*)\}$',r'\\mdphande{\1}{\2}','ten PHAN cua de -> \\mdphande',re.M)
    # 4) bang dap an
    if '\\textbf{BẢNG ĐÁP ÁN}' in s:
        s=sub(s,r'\\par\\medskip\\noindent\\textbf\{BẢNG ĐÁP ÁN\}\\par\\smallskip\n\{\\renewcommand\{\\arraystretch\}\{1\.3\}\n',r'\\mdtieudedapan{BẢNG ĐÁP ÁN}\n','tieu de dap an')
        s=sub(s,r'\\noindent\\textbf\{(Phần I+)\} (\([^\n]*\))\\par\\smallskip',r'\\mdmucdapan{\1}{\2}','muc dap an')
        s=sub(s,r'\{\\centering\\begin\{tabular\}\{\|l\|([cl|]*)\}(.*?)\\end\{tabular\}\\par\}(\\par\\medskip)?',lambda m:'\\begin{mdbang}{l'+m.group(1).replace('|','')+'}'+m.group(2)+'\\end{mdbang}','bang dap an -> mdbang',re.S)
        s=sub(s,r'(\\end\{mdbang\})\n\}\n\\end\{loigiai\}',r'\1\n\\end{loigiai}','dong nhom dap an')
    # 5) hai bang canh nhau
    s=sub(s,r'\\noindent\\begin\{tabular\}\{@\{\}p\{\\dimexpr 0\.4997\\linewidth-2\\tabcolsep\\relax\}p\{\\dimexpr 0\.5003\\linewidth-2\\tabcolsep\\relax\}@\{\}\}',r'\\begin{mdhaicot}','khung 2 bang -> mdhaicot')
    s=sub(s,r'\{\\renewcommand\{\\arraystretch\}\{1\.3\}\\begin\{tabular\}\{\|((?:[lc]\|)+)\}(.*?)\\end\{tabular\}\}',lambda m:'\\begin{mdbangtrong}{'+m.group(1).replace('|','')+'}'+m.group(2)+'\\end{mdbangtrong}','bang trong khung 2 bang',re.S)
    if '\\begin{mdhaicot}' in s:
        k=s.find('\\begin{mdhaicot}'); e=s.find('\\end{tabular}',s.rfind('\\end{mdbangtrong}',k,k+8000)); s=s[:e]+'\\end{mdhaicot}'+s[e+len('\\end{tabular}'):]
    # 6) bang tong ket
    s=sub(s,r'\\begingroup\n\\small\n\\renewcommand\{\\arraystretch\}\{1\.45\}\n\\setlength\{\\tabcolsep\}\{4pt\}\n\\noindent\\begin\{tabularx\}\{\\linewidth\}\{[^\n]*?\}\\hline',r'\\begin{mdbangrong}{|L{0.165}|L{0.24}|Y|Y|}\\hline','bang tong ket -> mdbangrong')
    s=sub(s,r'\\end\{tabularx\}\n\\endgroup',r'\\end{mdbangrong}','dong bang tong ket')
    s=sub(s,r'\\vspace\{4pt\}(\\textbf\{2\.~Tứ)',r'\1','bo \\vspace{4pt} truoc muc 2 tong ket')
    # 7) dong canh giua con lai
    out=[];i=0;n=0
    while True:
        k=s.find('{\\centering',i)
        if k<0: out.append(s[i:]); break
        e=mb(s,k); inner=s[k+len('{\\centering'):e-1]
        if re.search(r'\\par\s*$',inner) and '&' not in inner and '\\begin{tabular}' not in inner:
            body_=re.sub(r'\\par\s*$','',inner).strip(); body_+=('\n' if re.search(r'(?<!\\)%',body_.split('\n')[-1]) else '')
            out.append(s[i:k]+'\\mdgiua{'+body_+'}'); n+=1
        else: out.append(s[i:e])
        i=e
    s=''.join(out)
    if n: log.append(f'{F}: dong canh giua -> \\mdgiua x{n}')
    p.write_text(s)
(root/'qa_ngunghia.txt').write_text('\n'.join(log)+'\n'); print('\n'.join(log))

# luoi so trong mdtab (*{n}{c})
for p in sorted((root/'parts').glob('*.tex')):
    s=p.read_text()
    s2,n=re.subn(r'\\mdtabbegin\s*\\begin\{tabular\}\{\*\{(\d+)\}\{c\}\}(.*?)\\end\{tabular\}\s*\\mdtabend',lambda m:'\\begin{mdluoi}{%s}'%m.group(1)+m.group(2)+'\\end{mdluoi}',s,flags=re.S)
    s2,n2=re.subn(r'\\mdgiua\{\\textbf\{Lời giải\}\}',r'\\mdloigiai',s2)
    if n or n2: p.write_text(s2); open(root/'qa_ngunghia.txt','a').write(f'{p.stem}: luoi so (mdtab) -> mdluoi x{n}; Loi giai (dang mdgiua) -> \\mdloigiai x{n2}\n')
