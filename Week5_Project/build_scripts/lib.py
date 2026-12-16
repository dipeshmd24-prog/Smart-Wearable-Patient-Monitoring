from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.enum.section import WD_ORIENT,WD_SECTION
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image
NAVY=RGBColor(0x1F,0x3A,0x5F)
d=Document()
s=d.sections[0]; s.page_width,s.page_height=Mm(210),Mm(297)
for a in("left_margin","right_margin"): setattr(s,a,Mm(18))
s.top_margin=Mm(17); s.bottom_margin=Mm(17)
st=d.styles["Normal"]; st.font.name="Calibri"; st.font.size=Pt(10.5); st.paragraph_format.space_after=Pt(5); st.paragraph_format.line_spacing=1.08
st.element.rPr.rFonts.set(qn("w:eastAsia"),"Calibri")
for n,z,sb in(("Heading 1",16,14),("Heading 2",12.5,10),("Heading 3",11,6)):
    h=d.styles[n]; h.font.name="Calibri"; h.font.size=Pt(z); h.font.bold=True; h.font.color.rgb=NAVY
    h.paragraph_format.space_before=Pt(sb); h.paragraph_format.space_after=Pt(4); h.paragraph_format.keep_with_next=True
def shade(cell,fill):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement("w:shd"); sh.set(qn("w:val"),"clear"); sh.set(qn("w:fill"),fill); tcPr.append(sh)
def rich(p,text,size=None,color=None):
    parts=text.split("**")
    for i,t in enumerate(parts):
        if not t: continue
        r=p.add_run(t); r.bold=(i%2==1)
        if size: r.font.size=Pt(size)
        if color: r.font.color.rgb=color
def H1(t): d.add_heading(t,1)
def H2(t): d.add_heading(t,2)
def H3(t,pb=False):
    h=d.add_heading(t,3)
    if pb: h.paragraph_format.page_break_before=True
def P(t,size=None,italic=False,align=None,after=None):
    p=d.add_paragraph(); rich(p,t,size)
    if italic:
        for r in p.runs: r.italic=True
    if align==1: p.alignment=1
    if after is not None: p.paragraph_format.space_after=Pt(after)
    return p
def BL(items,size=None):
    for t in items:
        p=d.add_paragraph(style="List Bullet"); rich(p,t,size); p.paragraph_format.space_after=Pt(2)
def STEPS(items):
    for i,t in enumerate(items,1):
        p=d.add_paragraph(); p.paragraph_format.left_indent=Mm(7); p.paragraph_format.first_line_indent=Mm(-7); p.paragraph_format.space_after=Pt(2)
        rich(p,f"**{i}.**\t"+t); p.paragraph_format.tab_stops.add_tab_stop(Mm(7))
def TAB(rows,widths,size=8.5,hdr=True,bold_first=False):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style="Table Grid"; t.autofit=False
    for g,w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),widths): g.set(qn("w:w"),str(int(w*56.7)))
    for j,w in enumerate(widths):
        for c in t.columns[j].cells: c.width=Mm(w)
    for i,r in enumerate(rows):
        tr=t.rows[i]
        trPr=tr._tr.get_or_add_trPr(); cs=OxmlElement("w:cantSplit"); trPr.append(cs)
        if i==0 and hdr:
            th=OxmlElement("w:tblHeader"); trPr.append(th)
        for j,v in enumerate(r):
            c=tr.cells[j]; p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(1); p.paragraph_format.line_spacing=1.0
            rich(p,str(v),size)
            if i==0 and hdr:
                shade(c,"DCE6F2")
                for run in p.runs: run.bold=True
            elif bold_first and j==0:
                for run in p.runs: run.bold=True
    d.add_paragraph().paragraph_format.space_after=Pt(2)
def FIG(path,width,cap,maxh=None):
    im=Image.open(path); h=width*im.height/im.width
    if maxh and h>maxh: width=width*maxh/h
    d.add_picture(path,width=Mm(width)); d.paragraphs[-1].alignment=1; d.paragraphs[-1].paragraph_format.space_after=Pt(1); d.paragraphs[-1].paragraph_format.keep_with_next=True
    p=P(cap,8.5,True,1,8)
def BOX(title,lines,fill="FFF2CC"):
    t=d.add_table(rows=1,cols=1); t.style="Table Grid"; c=t.cell(0,0); shade(c,fill); c.width=Mm(174)
    p=c.paragraphs[0]; rich(p,f"**{title}**",9.5)
    for l in lines:
        q=c.add_paragraph(); rich(q,l,9.5); q.paragraph_format.space_after=Pt(2)
    d.add_paragraph().paragraph_format.space_after=Pt(2)
def BREAK(): d.add_page_break()
def landscape():
    sec=d.add_section(WD_SECTION.NEW_PAGE); sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width,sec.page_height=Mm(297),Mm(210)
    sec.left_margin=sec.right_margin=Mm(14); sec.top_margin=Mm(14); sec.bottom_margin=Mm(14)
def portrait():
    sec=d.add_section(WD_SECTION.NEW_PAGE); sec.orientation=WD_ORIENT.PORTRAIT; sec.page_width,sec.page_height=Mm(210),Mm(297)
    sec.left_margin=sec.right_margin=Mm(18); sec.top_margin=Mm(17); sec.bottom_margin=Mm(17)
def footer():
    f=d.sections[0].footer; p=f.paragraphs[0]; p.alignment=1
    r=p.add_run("Week 4: Troubleshooting Guide and Maintenance Plan | Smart Wearable Patient Monitor | Page "); r.font.size=Pt(8); r.font.color.rgb=RGBColor(0x77,0x77,0x77)
    r2=p.add_run(); r2.font.size=Pt(8)
    for typ,txt in(("begin",None),(None," PAGE "),("end",None)):
        if typ: e=OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"),typ); r2._r.append(e)
        else: e=OxmlElement("w:instrText"); e.set(qn("xml:space"),"preserve"); e.text=txt; r2._r.append(e)
