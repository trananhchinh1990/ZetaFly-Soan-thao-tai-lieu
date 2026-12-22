# BUOC 2/5 (v2.2): chuan hoa bang theo muc bang so lieu (chi doi trinh bay). Dung: buoc2_chuanhoa_bang_v2.2.py <du_an> <ThongKe.csv>
import re,sys,csv,pathlib,collections
root=pathlib.Path(sys.argv[1]); rows=list(csv.reader(open(sys.argv[2],encoding='utf-8-sig')))[1:]
todo=collections.defaultdict(list)
for r in rows:
    if r[12] and r[11]=='bảng số liệu': todo[r[0]].append((int(r[1]),'A' if 'R5' in r[12] else 'B'))
log=[]
def match_brace(s,i):  # s[i]=='{' -> index sau '}'
    d=0
    for j in range(i,len(s)):
        if s[j]=='{': d+=1
        elif s[j]=='}':
            d-=1
            if d==0: return j+1
    raise ValueError
def split_top(s,sep):
    out=[];d=0;cur=0;i=0
    while i<len(s):
        c=s[i]
        if c=='{': d+=1
        elif c=='}': d-=1
        elif d==0 and s.startswith(sep,i) and not (sep=='&' and i>0 and s[i-1]=='\\'):
            out.append(s[cur:i]); i+=len(sep); cur=i; continue
        i+=1
    out.append(s[cur:]); return out
def unwrap(cell):
    # bo {\centering X\par}
    while True:
        k=cell.find('{\\centering')
        if k<0: break
        e=match_brace(cell,k); inner=cell[k+len('{\\centering'):e-1].strip()
        inner=re.sub(r'\\par\s*$','',inner).strip()
        cell=cell[:k]+'\x00'+inner+'\x01'+cell[e:]
    # cac doan -> makecell
    parts=[p.strip() for p in re.split(r'\x01\s*(?:\\par\s*)*\s*\x00|\\leavevmode\\newline|\\newline',cell)]
    parts=[p.replace('\x00','').replace('\x01','').strip() for p in parts]
    parts=[re.sub(r'^(\\par\s*)+|(\s*\\par)+$','',p).strip() for p in parts if p.replace('\\par','').strip()!='' or len(parts)==1]
    return parts
def fix_A(txt,start):
    m=re.compile(r'\\begin\{(tabular|longtable)\}').match(txt,start); env=m.group(1)
    sb=m.end(); se=match_brace(txt,sb); spec=txt[sb+1:se-1]
    end=txt.find('\\end{'+env+'}',se); body=txt[se:end]
    ncol=len(re.findall(r'[pmb]\{|(?<![\\\w])[lcr](?=\||$|@)',spec))
    newspec='|l|'+'c|'*(ncol-1)
    segs=split_top(body,'\\\\'); newsegs=[]
    for g in segs:
        pre=re.match(r'^(\s*(?:\\hline\s*|\\cline\{[^}]*\}\s*)*)',g).group(1); restg=g[len(pre):]
        if not restg.strip(): newsegs.append(g); continue
        cells=split_top(restg,'&'); nc=[]
        for ci,c in enumerate(cells):
            tail=re.search(r'\s*$',c).group(0)
            p=unwrap(c.strip())
            v=p[0] if len(p)==1 else '\\makecell['+('l' if ci==0 else 'c')+']{'+'\\\\ '.join(p)+'}'
            nc.append(' '+v+(' ' if ci<len(cells)-1 else tail))
        newsegs.append(pre+'&'.join(nc).lstrip(' ') if pre else '&'.join(nc).lstrip(' '))
    newbody='\\\\'.join(newsegs)
    newbody=re.sub(r'\\end(head|firsthead|foot|lastfoot)\b','',newbody)
    tab='\\begin{tabular}{'+newspec+'}'+newbody+'\\end{tabular}'
    # bo boc cu
    a=start; b=end+len('\\end{'+env+'}')
    pre=txt[:a]; post=txt[b:]
    pre=re.sub(r'(\\noindent\s*)$','',pre)
    mw=re.search(r'\{\\centering\s*(\\renewcommand\{\\arraystretch\}\{[\d.]+\}%?\s*)?$',pre)
    if mw and re.match(r'\s*\\par\}',post):
        pre=pre[:mw.start()]; post=re.sub(r'^\s*\\par\}','',post)
    return pre+'{\\centering \\renewcommand{\\arraystretch}{1.3}%\n'+tab+'\\par}'+post, ncol
def fix_B(txt,start):
    m=re.compile(r'\\begin\{tabular\}\{').match(txt,start); sb=m.end()-1; se=match_brace(txt,sb); spec=txt[sb+1:se-1]
    ns=re.sub(r'^(\|?)c','\\1l',spec,1)
    return txt[:sb+1]+ns+txt[se-1:]
for f,items in todo.items():
    p=root/'parts'/f'{f}.tex'; txt=p.read_text()
    starts=[]
    for ln,kind in items:
        off=sum(len(x)+1 for x in txt.split('\n')[:ln-1])
        k=re.compile(r'\\begin\{(tabular|longtable)\}').search(txt,off); starts.append((k.start(),kind,ln))
    for st,kind,ln in sorted(starts,reverse=True):
        if kind=='A': txt,nc=fix_A(txt,st); log.append(f'{f}:{ln} A -> |l|c..| {nc} cot, arraystretch 1.3, canh giua')
        else: txt=fix_B(txt,st); log.append(f'{f}:{ln} B -> cot dau l')
    p.write_text(txt)
# bang long trong khung dan 2 bang (p2)
p=root/'parts'/'p2.tex'; txt=p.read_text(); k=txt.find('\\begin{tabular}{@{}p{')
if k>0:
    e=txt.find('\\end{tabular}\\par',k) if False else None
    inner=[m.start() for m in re.finditer(r'\\begin\{tabular\}\{\|p',txt[k:k+6000])]
    for off in sorted(inner,reverse=True):
        st=k+off; m=re.compile(r'\\begin\{tabular\}').match(txt,st); sb=m.end(); se=match_brace(txt,sb); spec=txt[sb+1:se-1]
        end=txt.find('\\end{tabular}',se); body=txt[se:end]
        ncol=len(re.findall(r'[pmb]\{',spec))
        segs=split_top(body,'\\\\'); out=[]
        for g in segs:
            pre=re.match(r'^(\s*(?:\\hline\s*)*)',g).group(1); r_=g[len(pre):]
            if not r_.strip(): out.append(g); continue
            cells=[unwrap(c.strip()) for c in split_top(r_,'&')]
            out.append(pre+' & '.join(c[0] if len(c)==1 else '\\makecell{'+'\\\\ '.join(c)+'}' for c in cells)+' ')
        txt=txt[:st]+'{\\renewcommand{\\arraystretch}{1.3}\\begin{tabular}{|l|'+'c|'*(ncol-1)+'}'+'\\\\'.join(out)+'\\end{tabular}}'+txt[end+len('\\end{tabular}'):]
        log.append(f'p2: bang trong khung dan 2 bang -> |l|c|, 1.3')
    p.write_text(txt)
# bang dap an: an o ban hoc sinh, co chu thuong, 1.3, canh giua, cot dau l
for f in ['de01','de02','de03']:
    p=root/'parts'/f'{f}.tex'; txt=p.read_text()
    a=txt.find('\\par\\medskip\\noindent\\textbf{BẢNG ĐÁP ÁN}')
    if a<0: continue
    b=txt.find('\\end{tabular}\n}',a)+len('\\end{tabular}\n}')
    blk=txt[a:b]
    blk=blk.replace('{\\footnotesize\\setlength{\\tabcolsep}{3pt}\\renewcommand{\\arraystretch}{1.25}','{\\renewcommand{\\arraystretch}{1.3}')
    blk=re.sub(r'\\noindent\\begin\{tabular\}\{\|c\|','{\\\\centering\\\\begin{tabular}{|l|',blk)
    blk=re.sub(r'\\end\{tabular\}','\\\\end{tabular}\\\\par}',blk)
    txt=txt[:a]+'\\begin{loigiai}\n'+blk+'\n\\end{loigiai}'+txt[b:]
    p.write_text(txt); log.append(f'{f}: bang dap an -> 12pt, 1.3, canh giua, cot dau l; an o ban hoc sinh')
pathlib.Path(root/'qa_bang.txt').write_text('\n'.join(log)+'\n'); print(len(log)); print('\n'.join(log[-6:]))
