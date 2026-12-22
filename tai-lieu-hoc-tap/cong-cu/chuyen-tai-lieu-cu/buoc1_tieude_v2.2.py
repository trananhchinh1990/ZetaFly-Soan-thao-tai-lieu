# BUOC 1/5 (v2.2): ap tieu de va bang tong ket theo giao dien nhom (chi doi trinh bay, khong doi noi dung)
import re,sys,shutil,pathlib
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); ref=pathlib.Path(sys.argv[3])
if out.exists(): shutil.rmtree(out)
shutil.copytree(src,out)
log=[]
[shutil.copy(ref/x,out/x) for x in ('zetafly.cls','main.tex','main_hocsinh.tex','main_in.tex') if (ref/x).exists()]  # buoc sau: buoc2_chuanhoa_bang -> buoc3_ngunghia -> buoc4_cauhoi -> buoc5_lop_zetafly -> lint_giaodien_v2.2
def clean(t): return t.replace('}\\textbf{','').replace('~',' ').strip()
def P(name): return out/'parts'/f'{name}.tex'
def sub(s,pat,rep,name,what,flags=0):
    s2,n=re.subn(pat,rep,s,flags=flags); log.append(f'{name}: {what} x{n}'); return s2
for name in ['p1','p2']:
    s=P(name).read_text()
    s=sub(s,r'^\\textbf\{A\.~LÝ~THUYẾT\}$',r'\\mdtheoryheading{A. LÝ THUYẾT}',name,'A. LY THUYET -> \\mdtheoryheading',re.M)
    # tieu de La Ma trong phan A (dong rieng, truoc B. BAI TAP)
    a,b=s.split('\\textbf{B.~BÀI~TẬP}',1)
    a=sub(a,r'^\\textbf\{((?:I|II|III|IV|V))\}?\\textbf\{\.~([^}]*)\}$|^\\textbf\{((?:I|II|III|IV|V)\.~)\}\\textbf\{([^}]*)\}$|^\\textbf\{((?:I|II|III|IV|V)\.~[^}]*)\}$',
        lambda m:'\\mdsubtheory{'+clean(''.join(x for x in m.groups() if x) if not m.group(1) else m.group(1)+'. '+m.group(2))+'}',name,'tieu de La Ma phan A -> \\mdsubtheory',re.M)
    # muc con so (1. Dinh nghia / 2. Y nghia) dung ngay truoc khung ly thuyet -> dua vao dau khung
    a=sub(a,r'^\\textbf\{(\d)\}?\\textbf\{\.~([^}]*)\}\n\n\\begin\{lythuyet\}\{([^}]*)\}\n|^\\textbf\{(\d)\.~([^}]*)\}\n\n\\begin\{lythuyet\}\{([^}]*)\}\n',
        lambda m:(lambda g:'\\begin{lythuyet}{'+g[2]+'}\n\\textbf{'+g[0]+'. '+clean(g[1])+'}\\par\\smallskip\n')([x for x in m.groups() if x]),name,'muc con truoc khung -> vao khung',re.M)
    s=a+'\\textbf{B.~BÀI~TẬP}'+b
    s=sub(s,r'^\{\\centering \\textbf\{((?:I|II|III|IV)\.~BÀI~TẬP[^}]*)\}\\par\}$',lambda m:'{\\centering \\mdsubtheory{'+clean(m.group(1))+'}\\par}',name,'nhom bai tap -> \\mdsubtheory',re.M)
    P(name).write_text(s)
# tieu de phan
def title(name,two=False):  # \mdparttitle khong tham so (v1.5)
    s=P(name).read_text()
    if two: s=sub(s,r'\A\{\\centering \\textbf\{\s*(.*?)\}\\par\}\n\n\{\\centering \\textbf\{(.*?)\}\\par\}',lambda m:'\\mdparttitle{%s\\\\ %s}'%(m.group(1),m.group(2)),name,'tieu de phan 2 dong -> \\mdparttitle')
    else: s=sub(s,r'\A\{\\centering \\textbf\{(.*?)\}\\par\}',lambda m:'\\mdparttitle{%s}'%m.group(1),name,'tieu de phan -> \\mdparttitle')
    P(name).write_text(s)
title('p1'); title('p2'); title('tonghop'); title('ontap',True)
for d in ['de01','de02','de03']: title(d,True)
# bang tong ket
s=P('tonghop').read_text()
s=sub(s,r'\\noindent\\renewcommand\{\\arraystretch\}\{1\.3\}\\begin\{tabular\}\{\|p\{2\.6cm\}\|p\{3\.6cm\}\|p\{5\.4cm\}\|p\{5\.4cm\}\|\}\\hline',
 lambda m:'\\begingroup\n\\small\n\\renewcommand{\\arraystretch}{1.45}\n\\setlength{\\tabcolsep}{4pt}\n\\noindent\\begin{tabularx}{\\linewidth}{|>{\\raggedright\\arraybackslash}p{0.165\\linewidth}|>{\\raggedright\\arraybackslash}p{0.24\\linewidth}|>{\\raggedright\\arraybackslash}X|>{\\raggedright\\arraybackslash}X|}\\hline','tonghop','bang tong ket -> tabularx')
i=s.find('\\begin{tabularx}'); j=s.find('\\end{tabular}',i)
if i>0 and j>0:
    blk=s[i:j]; blk=blk.replace('& \\(s^{2}=','& \\(\\displaystyle s^{2}=').replace(', \\(s=\\sqrt',', \\(\\displaystyle s=\\sqrt').replace('& \\(CV=','& \\(\\displaystyle CV=')
    s=s[:i]+blk+'\\end{tabularx}\n\\endgroup'+s[j+len('\\end{tabular}'):]
P('tonghop').write_text(s)
(out/'qa_giaodien.txt').write_text('\n'.join(log)+'\n'); print('\n'.join(log))
