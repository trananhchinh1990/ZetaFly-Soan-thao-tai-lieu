# Kiem tra tep noi dung chi dung lenh ngu nghia (zetafly.cls v2.2). Dung: lint_giaodien_v2.2.py <du_an hoac du_an/parts>
import re,sys,pathlib,collections
sys.stdout.reconfigure(encoding='utf-8',errors='replace')  # Windows
CAM={r'\\vspace':'khoang cach','\\\\medskip':'khoang cach','\\\\smallskip':'khoang cach','\\\\bigskip':'khoang cach',r'\\noindent':'canh le',
     r'\\centering':'canh le',r'\\raggedleft':'canh le',r'\\raggedright':'canh le',r'\\hfill':'canh le',r'\\renewcommand\{\\arraystretch\}':'bang',
     r'\\setlength':'kich thuoc',r'\\mdtabbegin':'bang cu',r'\\begin\{tabular\}':'bang tho',r'\\begin\{tabularx\}':'bang tho',r'\\begin\{longtable\}':'bang tho',
     r'\\footnotesize':'co chu',r'(?<!font=)\\small\b':'co chu',r'(?<!font=)\\large':'co chu',r'\\textcolor':'mau',r'\\color\{':'mau',
     r'\\underline\{\\textbf\{[A-D]':'danh dau dap an thu cong (dung \\True)',r'^\\textbf\{(Câu|Bài|Ví~dụ|Ví dụ)[~ ]\d(?!.*&)':'nhan cau thu cong (tu dong)',
     r'\\begin\{loigiai\}':'loi giai cu (dung \\loigiai{})',r'\\includegraphics':'anh tho (dung \\mdhinh)',r'\\(newpage|pagebreak)\b':'ep ngat trang (dung \\Needspace)',r'\\hline':'vien bang trong noi dung (theme tu ke)',r"\\makecell":"o nhieu dong cu (dung \\mdo)",r'\\bangdapan\{':'bang dap an go tay (dung \\bangdapantudong)',r'(?<!\\)~':'dau ~ (dung dau cach)',r'\\renewcommand\{\\frac':'dinh nghia lai \\frac',r'^\\textbf\{[A-D]\.':'phuong an thu cong (dung \\choice)'}
root=pathlib.Path(sys.argv[1]); tot=collections.Counter(); ex=[]
parts=root/'parts' if (root/'parts').is_dir() else root; tep=sorted(parts.glob('*.tex'))
if not tep: print(f'LOI  khong co tep .tex nao trong {parts}: CHUA KIEM GI'); sys.exit(1)
for p in tep:
    if p.stem=='bia': continue
    txt=p.read_text(encoding='utf-8'); inlg=set(); pos=0
    for m in re.finditer(r'\\loigiai\{',txt):
        d=0
        for j in range(m.end()-1,len(txt)):
            if txt[j]=='{' and txt[j-1]!='\\': d+=1
            elif txt[j]=='}' and txt[j-1]!='\\':
                d-=1
                if d==0: break
        inlg.update(range(txt[:m.start()].count('\n')+1, txt[:j].count('\n')+2))
    for n,l in enumerate(txt.split('\n'),1):
        if l.lstrip().startswith('%'): continue
        if '\\begin{tikzpicture}' in l: l=re.sub(r'\\begin\{tikzpicture\}\[[^\]]*\]','',l)
        for k,v in CAM.items():
            if v.startswith('phuong an') and n in inlg: continue
            for _ in re.finditer(k,l):
                tot[(p.stem,k)]+=1; ex.append(f'{p.stem}:{n}: {k} | {l.strip()[:90]}')
print(f'Da quet {len(tep)} tep. TONG VI PHAM:',sum(tot.values()))
for (f,k),v in sorted(tot.items()): print(f'  {f:8s} {k:40s} {v}')
if ex: print('\n'.join(ex[:25]))
sys.exit(1 if tot else 0)
