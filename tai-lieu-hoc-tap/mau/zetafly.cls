% zetafly.cls -- LOP TAI LIEU NHOM ZetaFly v2.2 (2026-11-04) -- doi ten tep thanh zetafly.cls khi dung
% Giao dien kieu CSS: BANG BIEN SO (tokens) + THANH PHAN (components) + 1 luat khoang cach (margin collapse).
% Tep noi dung chi dung lenh ngu nghia; kiem bang lint_giaodien_v2.2.py.
% Tuy chon lop: hocsinh (an loi giai, dap an), in (bang mau xam cho may in den trang).
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{zetafly}[2026/11/04 Lop tai lieu nhom ZetaFly v2.2]
\newif\ifmathdbhidesol \mathdbhidesolfalse
\newif\ifmathdbshowid \mathdbshowidfalse
\newif\ifmd@in \md@infalse
\DeclareOption{hocsinh}{\mathdbhidesoltrue}
\DeclareOption{in}{\md@intrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax
\LoadClass[12pt,a4paper]{article}
\RequirePackage{pgfkeys,etoolbox}
\newcommand{\mdset}[1]{\pgfkeys{/md/.cd,#1}}
\newcommand{\mdtok}[1]{\pgfkeysvalueof{/md/#1}}
% ======================= BANG BIEN SO (TOKENS) =======================
\pgfkeys{/md/.cd,
  % --- trang ---
  trang/le/.initial=1.8cm, trang/headsep/.initial=4pt, trang/footskip/.initial=16pt,
  trang/thuong-hieu/.initial={ZetaFly.com}, trang/dau-trang/.initial={},
  % --- chu ---
  chu/doan-cach/.initial=5pt, chu/gian-dong/.initial=1.08,
  chu/ascent/.initial=0.891, chu/descent/.initial=0.216, % so do font Times New Roman / Liberation Serif
  font/tieude-phan/.initial=\large\bfseries,  font/tieude-muc/.initial=\large\bfseries,
  font/tieude-con/.initial=\bfseries,          font/muccon/.initial=\bfseries,
  font/loigiai/.initial=\bfseries,             font/nguon/.initial=\itshape,
  font/dapan/.initial=\bfseries,               font/bangrong/.initial=\small,
  font/phande/.initial=\bfseries,
  % --- khoang cach khoi (margin tren / duoi); co gian tu dong theo ti le ---
  khoi/gian/.initial=0.2, khoi/co/.initial=0.1,   % moi margin k thanh: k plus 0.2k minus 0.1k
  khoi/tieude-phan-chan/.initial=26.4pt, % tu mep tren vung chu den chan dong dau tieu de phan
  khoi/tieude-phan-duoi/.initial=8.5pt,
  khoi/tieude-muc-tren/.initial=8.5pt,  khoi/tieude-muc-duoi/.initial=12pt,
  khoi/tieude-con-tren/.initial=12pt, khoi/tieude-con-duoi/.initial=10pt,
  khoi/muccon-tren/.initial=7pt,      khoi/muccon-duoi/.initial=10pt,
  khoi/khung-tren/.initial=6pt,       khoi/khung-duoi/.initial=7pt,
  khoi/bang-tren/.initial=6pt,        khoi/bang-duoi/.initial=5pt,
  khoi/hinh-tren/.initial=6pt,        khoi/hinh-duoi/.initial=6pt,
  khoi/dapan-tren/.initial=13pt,      khoi/dapan-duoi/.initial=10pt,
  khoi/phande-tren/.initial=7pt,      khoi/phande-duoi/.initial=7pt,
  khoi/cau-tren/.initial=7pt,         khoi/loigiai-tren/.initial=7pt,  khoi/loigiai-duoi/.initial=7pt,
  % --- mau (ban man hinh) ---
  mau/khung-nen/.initial=blue!5, mau/khung-vien/.initial=blue!35,
  mau/bia-nen/.initial={RGB}{214,236,238}, mau/bia-dam/.initial={RGB}{0,98,112}, mau/bia-vua/.initial={RGB}{38,150,160},
  mau/bia-chu/.initial={RGB}{28,40,48},    mau/bia-nhan/.initial={RGB}{232,110,60},
  % --- khung ly thuyet ---
  khung/vien/.initial=0.45pt, khung/bo-goc/.initial=1mm, khung/dem-ngang/.initial=2.5mm, khung/dem-doc/.initial=2mm,
  % --- bang ---
  bang/gian-dong/.initial=1.3, bang/cach-cot/.initial=6pt, bang/vien/.initial=0.4pt,
  bangrong/gian-dong/.initial=1.45, bangrong/cach-cot/.initial=4pt,
  % --- cau hoi ---
  cau/nhan-vd/.initial={Ví dụ}, cau/nhan-bai/.initial={Bài}, cau/nhan-cau/.initial={Câu},
  font/nhan-cau/.initial=\bfseries, cau/sau-nhan/.initial=\quad,
  font/nhan-pa/.initial=\bfseries, cau/cach-pa/.initial=1em,
  cau/dung-gv/.initial=gachchan,     % gachchan | khong
  font/nhan-ds/.initial=\bfseries,
  loigiai/tieu-de/.initial={Lời giải}, loigiai/canh/.initial=\centering,
  % --- bang dap an tu dong ---
  dapan/tieu-de/.initial={BẢNG ĐÁP ÁN},
  dapan/ghichu-1/.initial={(mỗi câu 0,25 điểm; hàng dưới là mức độ dự kiến: NB nhận biết, TH thông hiểu, VD vận dụng)},
  dapan/ghichu-2/.initial={(mỗi câu 1,0 điểm; Đ = đúng, S = sai)},
  dapan/ghichu-3/.initial={(mỗi câu 0,5 điểm)},
  % --- bia (moi tai lieu khai bao rieng bang \mdset) ---
  bia/goc-trai/.initial={ZetaFly.com}, bia/goc-phai/.initial={Tài liệu ôn tập và luyện tập},
  bia/mon/.initial={TOÁN 12}, bia/chuong/.initial={}, bia/danh-muc/.initial={}, bia/chan/.initial={},
}
% Bang mau cho may in den trang (tuy chon lop [in])
\ifmd@in
  \pgfkeys{/md/.cd, mau/khung-nen=black!4, mau/khung-vien=black!55,
    mau/bia-nen={gray}{0.93}, mau/bia-dam={gray}{0.25}, mau/bia-vua={gray}{0.45}, mau/bia-chu={gray}{0}, mau/bia-nhan={gray}{0.1}}
\fi
% ======================= NEN TANG =======================
\RequirePackage[a4paper,top=\mdtok{trang/le},bottom=\mdtok{trang/le},left=\mdtok{trang/le},right=\mdtok{trang/le},headheight=14pt,headsep=\mdtok{trang/headsep},footskip=\mdtok{trang/footskip}]{geometry}
\RequirePackage{fancyhdr,lastpage}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyhead[L]{\small\textbf{\mdtok{trang/thuong-hieu}} \quad | \quad \mdtok{trang/dau-trang}}
\fancyfoot[C]{\textbf{\thepage}}
\RequirePackage{fontspec}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\IfFontExistsTF{Liberation Serif}{\setmainfont{Liberation Serif}}{\setmainfont{Latin Modern Roman}}}
\RequirePackage{amsmath,amssymb,mathtools,mathrsfs,graphicx,xcolor,enumitem,calc,array,environ}
\RequirePackage[export]{adjustbox}
\RequirePackage{tikz}\usetikzlibrary{arrows.meta}
\RequirePackage[most]{tcolorbox}
\RequirePackage{tabularx,diagbox,makecell}
\setlength{\parindent}{0pt}
\setlength{\parskip}{\mdtok{chu/doan-cach}}
\linespread{\mdtok{chu/gian-dong}}
\setkeys{Gin}{max width=\linewidth,keepaspectratio}
\providecommand{\tightlist}{}
\AtBeginDocument{\renewcommand{\vec}[1]{\overrightarrow{#1}}}
\RequirePackage[hidelinks,bookmarksopen,bookmarksnumbered=false]{hyperref}
% ======================= CO CHE KHOI (BOX MODEL + MARGIN COLLAPSE) =======================
% Mep khoi = hop chu (ascent/descent cua font) hoac vien. Khoang giua 2 khoi = max(margin duoi, margin tren),
% moi margin k co gian: k plus khoi/gian*k minus khoi/co*k.
\newcommand{\md@gl}[1]{\glueexpr\dimexpr\mdtok{#1}\relax plus \mdtok{khoi/gian}\dimexpr\mdtok{#1}\relax minus \mdtok{khoi/co}\dimexpr\mdtok{#1}\relax-\parskip\relax}
\newcommand{\md@tren}[1]{\par\addvspace{\md@gl{#1}}\nointerlineskip}
\newcommand{\md@duoi}[1]{\par\addvspace{\md@gl{#1}}}
\newcommand{\md@giu}{\par\nobreak}
\newcommand{\md@strut}{\vrule width\z@ height\mdtok{chu/ascent}\dimexpr\f@size pt\relax depth\mdtok{chu/descent}\dimexpr\f@size pt\relax\relax}
% ======================= THANH PHAN: TIEU DE (co muc luc / bookmark) =======================
\newcounter{mdphande}
\newcommand{\md@muc}[2]{\phantomsection\addcontentsline{toc}{#1}{#2}}
% \mdparttitle[ten ngan cho muc luc]{TIEU DE}
\NewDocumentCommand{\mdparttitle}{o m}{\mdkieu{cau}\setcounter{mdphande}{0}\md@xoadapan\clearpage
  \par{\centering\mdtok{font/tieude-phan}\rule{0pt}{\mdtok{khoi/tieude-phan-chan}}\md@muc{section}{\IfNoValueTF{#1}{#2}{#1}}#2\md@strut\par}\md@giu\md@duoi{khoi/tieude-phan-duoi}}
% \md@khoichu[muc luc]{khoa khoi}{khoa font}{canh}{noi dung}; muc luc/bookmark dat TRONG doan (khong chen vao giua 2 khoang cach)
\newcommand{\md@khoichu}[5][]{\md@tren{khoi/#2-tren}{#4\mdtok{font/#3}\md@strut#1#5\md@strut\par}\md@giu\md@duoi{khoi/#2-duoi}}
\newcommand{\mdtheoryheading}[1]{\md@khoichu[\md@muc{subsection}{#1}]{tieude-muc}{tieude-muc}{}{#1}\mdkieu{vd}}
\newcommand{\mdsubtheory}[1]{\md@khoichu[\md@muc{subsection}{#1}]{tieude-con}{tieude-con}{}{#1}}
\newcommand{\mdnhombt}[2][cau]{\md@khoichu[\md@muc{subsubsection}{#2}]{tieude-con}{tieude-con}{\centering}{#2}\mdkieu{#1}}
\newcommand{\mdmuccon}[1]{\md@khoichu{muccon}{muccon}{}{#1}}
\newcommand{\mdphande}[2]{\mdkieu{cau}\stepcounter{mdphande}\md@tren{khoi/phande-tren}{\mdtok{font/phande}\md@strut\md@muc{subsection}{#1}#1 {\normalfont\itshape #2}\md@strut\par}\md@giu\md@duoi{khoi/phande-duoi}}
\newcommand{\mdmucluc}{{\setcounter{tocdepth}{1}\tableofcontents}}
% ======================= KHUNG LY THUYET =======================
\newtcolorbox{mdtheorybox}{enhanced,breakable,colback=\mdtok{mau/khung-nen},colframe=\mdtok{mau/khung-vien},
  boxrule=\mdtok{khung/vien},arc=\mdtok{khung/bo-goc},left=\mdtok{khung/dem-ngang},right=\mdtok{khung/dem-ngang},
  top=\mdtok{khung/dem-doc},bottom=\mdtok{khung/dem-doc},before skip=\md@gl{khoi/khung-tren}+\parskip,after skip=\md@gl{khoi/khung-duoi}+\parskip}
\newcommand{\mathdbid}[1]{\ifmathdbshowid\par\noindent{\footnotesize\ttfamily[\detokenize{#1}]}\par\fi}
\newenvironment{lythuyet}[1]{\par\mathdbid{#1}\begin{mdtheorybox}}{\end{mdtheorybox}\par}
% ======================= CAU HOI (cu phap gan ex_test) =======================
\newcounter{mdcau}
\def\md@kieu{cau}
\newcommand{\mdkieu}[1]{\gdef\md@kieu{#1}\setcounter{mdcau}{0}}
\newcommand{\md@nhan}{\mdtok{cau/nhan-\md@kieu}~\arabic{mdcau}.}
\NewDocumentEnvironment{ex}{o m}{\par\mathdbid{#2}\md@tren{khoi/cau-tren}\leavevmode\md@strut
  \IfNoValueTF{#1}{\stepcounter{mdcau}{\mdtok{font/nhan-cau}\md@nhan}}{{\mdtok{font/nhan-cau}#1}}\mdtok{cau/sau-nhan}\ignorespaces}
  {\ifhmode\unskip\md@strut\fi\par}
\newcommand{\True}{}
\newif\ifmd@dung
\long\def\md@xetdung#1{\md@chk#1\True\@nil}% co \True trong #1 ?
\long\def\md@chk#1\True#2\@nil{\if\relax\detokenize{#2}\relax\md@dungfalse\else\md@dungtrue\fi}
\newcommand{\md@danhdau}[1]{\edef\md@tmp{\mdtok{cau/dung-gv}}\def\md@g{gachchan}\ifx\md@tmp\md@g\underline{#1}\else#1\fi}
\newcommand{\md@nhanpa}[2]{\md@xetdung{#2}{\mdtok{font/nhan-pa}\ifmd@dung\ifmathdbhidesol#1.\else\md@danhdau{#1}.\fi\else#1.\fi}}
\newcommand{\md@pa}[2]{\md@nhanpa{#1}{#2}~#2}
\newlength{\md@w}\newlength{\md@wmax}
\newcommand{\md@do}[2]{\settowidth{\md@w}{\md@pa{#1}{#2}}\ifdim\md@w>\md@wmax\setlength{\md@wmax}{\md@w}\fi\md@xetdung{#2}\ifmd@dung\gdef\md@dapan{#1}\fi}
\newcommand{\choice}[4]{\par\setlength{\md@wmax}{0pt}\gdef\md@dapan{?}%
  \md@do{A}{#1}\md@do{B}{#2}\md@do{C}{#3}\md@do{D}{#4}\md@ghiI%
  \noindent\ifdim\dimexpr\md@wmax+\mdtok{cau/cach-pa}\relax<0.25\linewidth
    \makebox[0.25\linewidth][l]{\md@pa{A}{#1}}\makebox[0.25\linewidth][l]{\md@pa{B}{#2}}\makebox[0.25\linewidth][l]{\md@pa{C}{#3}}\makebox[0.25\linewidth][l]{\md@pa{D}{#4}}%
  \else\ifdim\dimexpr\md@wmax+\mdtok{cau/cach-pa}\relax<0.5\linewidth
    \makebox[0.5\linewidth][l]{\md@pa{A}{#1}}\makebox[0.5\linewidth][l]{\md@pa{B}{#2}}\par\noindent
    \makebox[0.5\linewidth][l]{\md@pa{C}{#3}}\makebox[0.5\linewidth][l]{\md@pa{D}{#4}}%
  \else
    \md@pa{A}{#1}\par\noindent\md@pa{B}{#2}\par\noindent\md@pa{C}{#3}\par\noindent\md@pa{D}{#4}%
  \fi\fi\par}
\newcommand{\md@tf}[2]{\md@xetdung{#2}\edef#1{\ifmd@dung Đ\else S\fi}}
\newcommand{\md@ds}[2]{\par{\mdtok{font/nhan-ds}#1.} #2}
\newcommand{\choiceTF}[4]{\md@tf\md@va{#1}\md@tf\md@vb{#2}\md@tf\md@vc{#3}\md@tf\md@vd{#4}\md@ghiII{\md@va}{\md@vb}{\md@vc}{\md@vd}\md@ds{a}{#1}\md@ds{b}{#2}\md@ds{c}{#3}\md@ds{d}{#4}\par}
\newcommand{\shortans}[1]{\md@ghiIII{#1}}% dap so cau tra loi ngan (du lieu, khong in tai cau)
\newcommand{\mucdo}[1]{\md@ghimuc{#1}}% muc do NB/TH/VD (du lieu)
\newcommand{\loigiai}[1]{\ifmathdbhidesol\else\par\md@khoichu{loigiai}{loigiai}{\mdtok{loigiai/canh}}{\mdtok{loigiai/tieu-de}}#1\par\fi}
% ======================= BANG DAP AN TU DONG (moi de: tu \True, \shortans, \mucdo) =======================
\newcounter{md@nI}\newcounter{md@nII}\newcounter{md@nIII}\newcounter{md@nmuc}
\newcommand{\md@xoadapan}{\gdef\md@rI{}\gdef\md@rA{}\gdef\md@rM{}\gdef\md@bII{}\gdef\md@bIII{}%
  \setcounter{md@nI}{0}\setcounter{md@nII}{0}\setcounter{md@nIII}{0}\setcounter{md@nmuc}{0}}
\md@xoadapan
\newcommand{\md@ghiI}{\ifnum\value{mdphande}=1 \stepcounter{md@nI}%
  \xappto\md@rI{& \arabic{md@nI}}\xappto\md@rA{& \noexpand\textbf{\md@dapan}}\fi}
\newcommand{\md@ghimuc}[1]{\ifnum\value{mdphande}=1 \stepcounter{md@nmuc}\gappto\md@rM{& #1}\fi}
\newcommand{\md@ghiII}[4]{\ifnum\value{mdphande}=2 \stepcounter{md@nII}%
  \xappto\md@bII{\arabic{md@nII} & #1 & #2 & #3 & #4 \noexpand\\}\fi}
\newcommand{\md@ghiIII}[1]{\ifnum\value{mdphande}=3 \stepcounter{md@nIII}%
  \xappto\md@bIII{\arabic{md@nIII} & }\gappto\md@bIII{#1 \\}\fi}
\newcommand{\md@bangdap}[2]{\begingroup\md@kieubang\begin{tabular}{#1}\md@ke\md@body\md@hetke\end{tabular}\endgroup}
\newcommand{\bangdapantudong}{\ifmathdbhidesol\else
  \mdtieudedapan{\mdtok{dapan/tieu-de}}%
  \mdmucdapan{Phần I}{\mdtok{dapan/ghichu-1}}%
  \edef\md@body{Câu \unexpanded\expandafter{\md@rI}\noexpand\\ Đáp án \unexpanded\expandafter{\md@rA}\noexpand\\
    \ifnum\value{md@nmuc}=\value{md@nI} Mức \unexpanded\expandafter{\md@rM}\noexpand\\\fi}%
  \md@tren{khoi/bang-tren}{\centering\md@bangdap{|l|*{\arabic{md@nI}}{c|}}{}\par}\md@duoi{khoi/bang-duoi}%
  \mdmucdapan{Phần II}{\mdtok{dapan/ghichu-2}}%
  \edef\md@body{Câu & a) & b) & c) & d) \noexpand\\ \unexpanded\expandafter{\md@bII}}%
  \md@tren{khoi/bang-tren}{\centering\md@bangdap{|l|c|c|c|c|}{}\par}\md@duoi{khoi/bang-duoi}%
  \mdmucdapan{Phần III}{\mdtok{dapan/ghichu-3}}%
  \edef\md@body{Câu & Đáp án \noexpand\\ \unexpanded\expandafter{\md@bIII}}%
  \md@tren{khoi/bang-tren}{\centering\md@bangdap{|l|l|}{}\par}\md@duoi{khoi/bang-duoi}%
  \fi}
\newcommand{\mdtieudedapan}[1]{\md@khoichu{dapan}{dapan}{}{#1}}
\newcommand{\mdmucdapan}[2]{\md@tren{khoi/dapan-tren}{\md@strut{\mdtok{font/dapan}#1} #2\md@strut\par}\md@giu\md@duoi{khoi/dapan-duoi}}
% ======================= DONG, HINH =======================
\newcommand{\mdgiua}[1]{{\centering #1\par}}
\newcommand{\mdnguon}[1]{{\raggedleft\mdtok{font/nguon}#1\par}}
\newcommand{\mdvua}[1]{\par\noindent\adjustbox{max width=\linewidth}{#1}\par}
% \mdhinh[ti le be rong dong]{tep}: hinh la mot khoi canh giua
\NewDocumentCommand{\mdhinh}{O{1} m}{\md@tren{khoi/hinh-tren}{\centering\includegraphics[width=#1\linewidth]{#2}\par}\md@duoi{khoi/hinh-duoi}}
% ======================= BANG (tabular; vien va gian dong do lop quy dinh) =======================
% Moi bang so lieu: tu ke vien quanh va duong ngang sau moi hang (\everycr), noi dung khong co \hline.
\setlength{\arrayrulewidth}{\mdtok{bang/vien}}
\newcommand{\md@ke}{\hline\noalign{\global\everycr{\noalign{\hrule height\arrayrulewidth}}}}
\newcommand{\md@hetke}{\noalign{\global\everycr{}}}
\def\md@bars#1{\md@barsloop#1\relax}
\def\md@barsloop#1{\ifx\relax#1\else#1|\expandafter\md@barsloop\fi}
\newcommand{\md@kieubang}{\renewcommand{\arraystretch}{\mdtok{bang/gian-dong}}\setlength{\tabcolsep}{\mdtok{bang/cach-cot}}}
% \begin{mdbang}{lcc} ... \end{mdbang}  -> |l|c|c|, ke ngang moi hang
\newenvironment{mdbang}[1]{\md@tren{khoi/bang-tren}\begingroup\centering\md@kieubang
  \edef\md@spec{|\md@bars{#1}}\expandafter\tabular\expandafter{\md@spec}\md@ke}
 {\md@hetke\endtabular\par\endgroup\md@duoi{khoi/bang-duoi}}
% Bang trong o cua \mdhaicot
\newenvironment{mdbangtrong}[1]{\begingroup\md@kieubang\edef\md@spec{|\md@bars{#1}}\expandafter\tabular\expandafter{\md@spec}\md@ke}
 {\md@hetke\endtabular\endgroup}
% O nhieu dong: \mdo{dong 1\\ dong 2}, \mdo[l]{...} o cot dau
\newcommand{\mdo}[2][c]{{\everycr{}\makecell[#1]{#2}}}
% Luoi so lieu goc (khong ke): \begin{mdluoi}{10}
\newenvironment{mdluoi}[1]{\md@tren{khoi/bang-tren}\begingroup\centering\renewcommand{\arraystretch}{\mdtok{bang/gian-dong}}\tabular{*{#1}{c}}}
 {\endtabular\par\endgroup\md@duoi{khoi/bang-duoi}}
% Bang rong het dong (tong ket): cot L{ti le} trai co dinh, Y trai gian; spec ghi ke doc: {|L{0.165}|L{0.24}|Y|Y|}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1\linewidth}}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newenvironment{mdbangrong}[1]{\md@tren{khoi/bang-tren}\begingroup\mdtok{font/bangrong}%
  \renewcommand{\arraystretch}{\mdtok{bangrong/gian-dong}}\setlength{\tabcolsep}{\mdtok{bangrong/cach-cot}}%
  \noindent\tabularx{\linewidth}{#1}\md@ke}
 {\md@hetke\endtabularx\par\endgroup\md@duoi{khoi/bang-duoi}}
% Hai cot canh nhau: \mdhaicot{noi dung trai}{noi dung phai}
\newcommand{\mdhaicot}[2]{\md@tren{khoi/bang-tren}\noindent\begin{minipage}[t]{0.5\linewidth}\centering #1\end{minipage}\begin{minipage}[t]{0.5\linewidth}\centering #2\end{minipage}\par\md@duoi{khoi/bang-duoi}}
% ======================= BIA (thong so qua \mdset{bia/...}; hinh minh hoa: \mdbiaminhhoa) =======================
\providecommand{\mdbiaminhhoa}{}
\newcommand{\mdbia}{\thispagestyle{empty}\setcounter{page}{0}%
  \md@mau{bgteal}{mau/bia-nen}\md@mau{dkteal}{mau/bia-dam}\md@mau{mdteal}{mau/bia-vua}\md@mau{ink}{mau/bia-chu}\md@mau{accent}{mau/bia-nhan}%
  \begin{tikzpicture}[remember picture,overlay]
  \fill[bgteal!45] (current page.south west) rectangle (current page.north east);
  \fill[dkteal] ([yshift=-5.2cm]current page.north west) rectangle (current page.north east);
  \node[anchor=north west,text=white,font=\fontsize{15}{18}\selectfont\bfseries] at ([xshift=1.8cm,yshift=-1.4cm]current page.north west) {\mdtok{bia/goc-trai}};
  \node[anchor=north east,text=white,font=\fontsize{13}{16}\selectfont] at ([xshift=-1.8cm,yshift=-1.5cm]current page.north east) {\mdtok{bia/goc-phai}};
  \node[text=white,font=\fontsize{54}{60}\selectfont\bfseries] at ([yshift=-3.55cm]current page.north) {\mdtok{bia/mon}};
  \node[fill=white,draw=mdteal,line width=1.6pt,rounded corners=18pt,inner xsep=26pt,inner ysep=24pt,
        text width=14.6cm,align=center,text=ink,font=\fontsize{27}{35}\selectfont\bfseries]
    (box) at ([yshift=-9.6cm]current page.north) {\mdtok{bia/chuong}};
  \mdbiaminhhoa
  \node[anchor=south,text width=16cm,align=center,text=ink,font=\fontsize{13}{20}\selectfont]
    at ([yshift=1.8cm]current page.south) {\mdtok{bia/danh-muc}};
  \fill[dkteal] (current page.south west) rectangle ([yshift=1.0cm]current page.south east);
  \node[text=white,font=\fontsize{11}{13}\selectfont] at ([yshift=0.5cm]current page.south) {\mdtok{bia/chan}};
  \end{tikzpicture}\clearpage}
\newcommand{\md@mau}[2]{\edef\md@tmp{\mdtok{#2}}\expandafter\md@mau@\md@tmp\@nil{#1}}
\def\md@mau@#1#2\@nil#3{\definecolor{#3}{#1}{#2}}
\endinput
