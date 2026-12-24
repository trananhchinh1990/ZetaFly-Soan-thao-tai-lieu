#!/usr/bin/env python3
"""Dong goi mot ki nang cho AI khong doc duoc repo.
Dung: python3 gop_ngu_canh.py <ki nang>         -> ngu_canh_<ten>.md : MOT tep chu, cho AI chi chat
      python3 gop_ngu_canh.py <ki nang> --zip   -> ki_nang_<ten>.zip : ca quy tac, mau, cong cu, cho noi quan li ki nang
<ki nang>: tai-lieu-hoc-tap | so-tay-cong-thuc"""
import pathlib, re, sys, zipfile
G = pathlib.Path(__file__).resolve().parent
BO = {
    'tai-lieu-hoc-tap': ['SKILL.md', 'QUY_TAC_NOI_DUNG_CAU_TRUC.md', 'QUY_TAC_GIAO_DIEN_ZETAFLY.md', 'mau/main.tex',
                         'mau/parts/bai_mau.tex', 'mau/parts/de_mau.tex'],
    'so-tay-cong-thuc': ['SKILL.md', 'QUY_TAC_SO_TAY_CONG_THUC.md', 'mau/noidung.tex'],
}
ds = [a for a in sys.argv[1:] if a != '--zip']
if len(ds) != 1 or ds[0] not in BO:
    sys.exit(__doc__)
k = ds[0]
doc = lambda p: (G / p).read_text(encoding='utf-8').strip()
luat = doc('AGENTS.md'); luat = luat[luat.index('## Luật chung'):]
if '--zip' in sys.argv:
    # goi doc lap: SKILL.md kem luat chung; duong dan tinh tu thu muc ki nang
    sua = lambda s: s.replace('../RA_SOAT_TOAN.md', 'RA_SOAT_TOAN.md').replace(f'{k}/', '')
    o = G / f'ki_nang_{k}.zip'
    with zipfile.ZipFile(o, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in sorted((G / k).rglob('*')):
            t = p.relative_to(G / k).as_posix()
            if not p.is_file() or '__pycache__' in t or p.suffix in ('.aux', '.log', '.out', '.toc', '.pdf'):
                continue
            if t == 'SKILL.md':
                z.writestr(f'{k}/{t}', sua(doc(f'{k}/{t}')) + '\n\n' + luat + '\n')
            elif t.endswith('.md'):
                z.writestr(f'{k}/{t}', sua(doc(f'{k}/{t}')) + '\n')
            else:
                z.write(p, f'{k}/{t}')
        for t in ('RA_SOAT_TOAN.md', 'kiem.py', 'LICENSE'):
            z.write(G / t, f'{k}/{t}')
    print(o.name, o.stat().st_size, 'byte')
else:
    mo = ('Tệp này gộp đủ quy tắc và mẫu của một kĩ năng; không cần tệp nào khác. Bạn chỉ chat, không chạy được lệnh: '
          'làm theo mục "Nếu AI không chạy được lệnh".')
    ra = [mo, luat]
    for t in BO[k] + ['../RA_SOAT_TOAN.md']:
        s = doc(f'{k}/{t}')
        s = re.sub(r'\A---\n.*?\n---\n', '', s, flags=re.S).strip()
        if t == 'SKILL.md':  # bang "Viec -> Doc" vo nghia khi moi thu da nam trong mot tep
            s = re.sub(r'## Việc → Đọc\n.*?(?=\n## )', '', s, flags=re.S)
        ra.append(f'# TỆP: {t.replace("../", "")}\n\n' + (f'```latex\n{s}\n```' if t.endswith('.tex') else s))
    s = '\n\n---\n\n'.join(ra) + '\n'
    o = G / f'ngu_canh_{k}.md'
    o.write_text(s, encoding='utf-8')
    print(o.name, len(s), 'ki tu')
