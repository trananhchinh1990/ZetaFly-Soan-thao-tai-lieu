#!/usr/bin/env python3
"""Gop mot ki nang thanh MOT tep van ban, de dan hoac tai len bat ki AI nao khong doc duoc repo.
Dung: python3 gop_ngu_canh.py tai-lieu-hoc-tap | so-tay-cong-thuc   ->  ngu_canh_<ten>.md"""
import pathlib, sys
G = pathlib.Path(__file__).resolve().parent
BO = {
    'tai-lieu-hoc-tap': ['SKILL.md', 'QUY_TAC_NOI_DUNG_CAU_TRUC.md', 'QUY_TAC_GIAO_DIEN_ZETAFLY.md', 'mau/main.tex',
                         'mau/parts/bia.tex', 'mau/parts/bai_mau.tex', 'mau/parts/de_mau.tex', 'mau/parts/dapan.tex'],
    'so-tay-cong-thuc': ['SKILL.md', 'QUY_TAC_SO_TAY_CONG_THUC.md', 'mau/main_mau.tex', 'mau/noidung_mau.tex'],
}
if len(sys.argv) != 2 or sys.argv[1] not in BO:
    sys.exit(__doc__)
k = sys.argv[1]
ra = [(G / 'AGENTS.md').read_text(encoding='utf-8'), '\n\n---\n\n# TỆP: RA_SOAT_TOAN.md\n\n' + (G / 'RA_SOAT_TOAN.md').read_text(encoding='utf-8').strip()]
for t in BO[k]:
    s = (G / k / t).read_text(encoding='utf-8').strip()
    ra.append(f'\n\n---\n\n# TỆP: {k}/{t}\n\n' + (f'```latex\n{s}\n```' if t.endswith('.tex') else s))
o = G / f'ngu_canh_{k}.md'
o.write_text(''.join(ra) + '\n', encoding='utf-8')
print(o.name, len(''.join(ra)), 'ki tu')
