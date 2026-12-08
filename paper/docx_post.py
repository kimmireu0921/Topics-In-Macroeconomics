"""Finish EPS_paper.docx after pandoc: Times New Roman everywhere, page numbers "n / N" in the footer, the Yonsei
emblem as a washed-out watermark at the center of every page, borders on every table, and a bookmark on every table
caption so that "Table N" in the text links to its table (figures and sections get their bookmarks from pandoc).

  python3 docx_post.py EPS_paper.docx
There is no printed table of contents: the headings use Word's built-in Heading styles, so they appear in Word's
navigation pane and become PDF bookmarks when the file is exported to PDF.
"""
import os
import re
import shutil
import sys
import tempfile
import zipfile

EMBLEM = os.path.expanduser("~/.claude/assets/yonsei-emblem.png")
TNR = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman" />'
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
WM_IN = 4.0                                    # watermark width and height, inches
WM = int(WM_IN * 914400)
RUN = f'<w:rPr>{TNR}<w:sz w:val="20" /></w:rPr>'


def field(code, shown):
    return (f'<w:r>{RUN}<w:fldChar w:fldCharType="begin" /></w:r>'
            f'<w:r>{RUN}<w:instrText xml:space="preserve"> {code} </w:instrText></w:r>'
            f'<w:r>{RUN}<w:fldChar w:fldCharType="separate" /></w:r>'
            f'<w:r>{RUN}<w:t>{shown}</w:t></w:r>'
            f'<w:r>{RUN}<w:fldChar w:fldCharType="end" /></w:r>')


FOOTER = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:ftr {NS}><w:p><w:pPr><w:jc w:val="center" /></w:pPr>'
          + field("PAGE", "1") + f'<w:r>{RUN}<w:t xml:space="preserve"> / </w:t></w:r>' + field("NUMPAGES", "1")
          + '</w:p></w:ftr>')

HEADER = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr {NS}><w:p><w:pPr><w:spacing w:before="0" w:after="0" /><w:rPr><w:sz w:val="2" /></w:rPr></w:pPr><w:r><w:rPr><w:sz w:val="2" /></w:rPr><w:drawing>
<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="0" behindDoc="1" locked="1" layoutInCell="1" allowOverlap="1">
<wp:simplePos x="0" y="0" /><wp:positionH relativeFrom="page"><wp:align>center</wp:align></wp:positionH>
<wp:positionV relativeFrom="page"><wp:align>center</wp:align></wp:positionV><wp:extent cx="{WM}" cy="{WM}" />
<wp:effectExtent l="0" t="0" r="0" b="0" /><wp:wrapNone /><wp:docPr id="9001" name="Yonsei emblem watermark" />
<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1" /></wp:cNvGraphicFramePr>
<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic>
<pic:nvPicPr><pic:cNvPr id="9001" name="yonsei_emblem.png" /><pic:cNvPicPr /></pic:nvPicPr>
<pic:blipFill><a:blip r:embed="rIdWatermark"><a:lum bright="70000" contrast="-70000" /></a:blip><a:stretch><a:fillRect /></a:stretch></pic:blipFill>
<pic:spPr><a:xfrm><a:off x="0" y="0" /><a:ext cx="{WM}" cy="{WM}" /></a:xfrm><a:prstGeom prst="rect"><a:avLst /></a:prstGeom></pic:spPr>
</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r></w:p></w:hdr>'''

HEADER_RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/'
               'package/2006/relationships"><Relationship Id="rIdWatermark" Type="http://schemas.openxmlformats.org/'
               'officeDocument/2006/relationships/image" Target="media/yonsei_emblem.png" /></Relationships>')

BORDERS = ('<w:tblBorders>' + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="000000" />'
                                      for s in ("top", "left", "bottom", "right", "insideH", "insideV")) + '</w:tblBorders>')


def fonts(xml):
    """Every font declaration becomes Times New Roman (theme fonts included)."""
    return re.sub(r"<w:rFonts\b[^>]*/>", TNR, xml)


def tables(doc):
    def tblpr(m):
        p = re.sub(r"<w:tblBorders>.*?</w:tblBorders>", "", m.group(0), flags=re.S)
        for anchor in ("<w:shd", "<w:tblLayout", "<w:tblCellMar", "<w:tblLook", "<w:tblCaption", "</w:tblPr>"):
            if anchor in p:
                return p.replace(anchor, BORDERS + anchor, 1)
    doc = re.sub(r"<w:tblPr>.*?</w:tblPr>", tblpr, doc, flags=re.S)
    # keep each table on one page: rows never split, and every row but the last stays with the next one
    def keep(m):
        t = m.group(0)
        rows = re.findall(r"<w:tr>.*?</w:tr>", t, flags=re.S)
        for r in rows[:-1]:
            r2 = (r.replace("<w:trPr>", "<w:trPr><w:cantSplit />", 1) if "<w:trPr>" in r
                  else r.replace("<w:tr>", "<w:tr><w:trPr><w:cantSplit /></w:trPr>", 1))
            r2 = re.sub(r"<w:pPr>(<w:pStyle [^>]*/>)?", lambda q: "<w:pPr>" + (q.group(1) or "") + "<w:keepNext />", r2)
            r2 = re.sub(r"<w:p>(?!<w:pPr>)", "<w:p><w:pPr><w:keepNext /></w:pPr>", r2)
            t = t.replace(r, r2, 1)
        return t
    # wide tables (7 or more columns): 8.5 pt and narrow cell margins; long ones may break across pages between rows
    def wide(m):
        t = m.group(0)
        if len(re.findall(r"<w:gridCol\b", t)) < 7:
            return t
        t = re.sub(r"<w:r>(?:<w:rPr>(.*?)</w:rPr>)?(?=<w:t\b)", lambda q: "<w:r><w:rPr>" + (q.group(1) or "") + '<w:sz w:val="17" /></w:rPr>', t, flags=re.S)
        mar = '<w:tblCellMar><w:left w:w="50" w:type="dxa" /><w:right w:w="50" w:type="dxa" /></w:tblCellMar>'
        t = re.sub(r"<w:tblCellMar>.*?</w:tblCellMar>", "", t, count=1, flags=re.S)
        return re.sub(r"(<w:tblLook|</w:tblPr>)", mar + r"\1", t, count=1)
    doc = re.sub(r"<w:tbl>.*?</w:tbl>", wide, doc, flags=re.S)
    doc = re.sub(r"<w:tbl>.*?</w:tbl>", lambda m: m.group(0) if m.group(0).count("<w:tr>") > 22 else keep(m), doc, flags=re.S)
    # a little air between a table and the paragraph under it
    doc = re.sub(r'(</w:tbl>\s*<w:p><w:pPr><w:pStyle w:val="(?:FirstParagraph|BodyText)" />)', r'\1<w:spacing w:before="160" />', doc)
    # bookmark tblN on the caption paragraph "Table N. ..." so that links to #tblN land on the table
    n = [0]

    def cap(m):
        num = re.search(r"<w:t[^>]*>\s*Table (A?\d+)[.:]", m.group(0))
        if not num:
            return m.group(0)
        n[0] += 1
        bid = 8000 + n[0]
        p = m.group(0).replace("</w:pPr>", f'</w:pPr><w:bookmarkStart w:id="{bid}" w:name="tbl{num.group(1)}" />', 1)
        return p[:-len("</w:p>")] + f'<w:bookmarkEnd w:id="{bid}" /></w:p>'
    return re.sub(r'<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val="TableCaption" />.*?</w:p>', cap, doc, flags=re.S), n[0]


def main(path):
    tmp = tempfile.mkdtemp()
    with zipfile.ZipFile(path) as z:
        z.extractall(tmp)
    rd = lambda p: open(os.path.join(tmp, p), encoding="utf-8").read()
    wr = lambda p, s: open(os.path.join(tmp, p), "w", encoding="utf-8").write(s)

    # fonts: styles, theme, explicit runs
    wr("word/styles.xml", fonts(rd("word/styles.xml")))
    th = rd("word/theme/theme1.xml")
    th = re.sub(r'(<a:(?:major|minor)Font>\s*<a:latin typeface=")[^"]*', r"\1Times New Roman", th)
    wr("word/theme/theme1.xml", th)
    # notes under tables ("Source: ..."): 9 pt, small gap above, as in AHKR's "Notes:" lines
    st = rd("word/styles.xml")
    st = re.sub(r'(<w:style [^>]*w:styleId="TableNote"[^>]*>.*?)(</w:style>)',
                lambda m: re.sub(r"<w:pPr>.*?</w:pPr>|<w:rPr>.*?</w:rPr>", "", m.group(1), flags=re.S)
                + '<w:pPr><w:spacing w:before="60" w:after="200" /></w:pPr><w:rPr><w:sz w:val="18" /></w:rPr>' + m.group(2),
                st, count=1, flags=re.S)
    wr("word/styles.xml", st)
    # links: dark blue, no underline, as in a typeset paper
    st = rd("word/styles.xml")
    st = re.sub(r'(w:styleId="Hyperlink".*?<w:rPr>).*?(</w:rPr>)', r'\1<w:color w:val="0563C1" />\2', st, count=1, flags=re.S)
    st = st.replace("</w:styles>", '<w:style w:type="paragraph" w:customStyle="1" w:styleId="RefEntry"><w:name w:val="Reference Entry" />'
                    '<w:basedOn w:val="BodyText" /><w:qFormat /><w:pPr><w:spacing w:before="0" w:after="60" w:line="240" w:lineRule="auto" />'
                    '</w:pPr><w:rPr><w:sz w:val="18" /><w:szCs w:val="18" /></w:rPr></w:style></w:styles>', 1)
    wr("word/styles.xml", st)

    doc = fonts(rd("word/document.xml"))
    # A page-break paragraph right before a heading spills onto a page of its own when the text before it fills its page
    # exactly, leaving a blank page; put the break on the heading instead (Dec 8, 2026).
    doc = re.sub(r'<w:p><w:r><w:br w:type="page"/></w:r></w:p>(\s*(?:<w:bookmark(?:Start|End)[^>]*/>\s*)*)'
                 r'<w:p><w:pPr><w:pStyle w:val="(Heading\d)" />',
                 r'\1<w:p><w:pPr><w:pStyle w:val="\2" /><w:pageBreakBefore />', doc)
    # References: 9 pt, single-spaced, little space between entries (page limit: 20 pages with references). A paragraph
    # style (RefEntry, added to styles.xml above) carries the size, so runs inherit it and no run properties are rewritten.
    doc = re.sub(r'(<w:t[^>]*>References</w:t></w:r></w:p>)(.*?)(?=<w:p><w:pPr><w:pStyle w:val="Heading1" /><w:pageBreakBefore />)',
                 lambda m: m.group(1) + re.sub(r'<w:pStyle w:val="(?:BodyText|FirstParagraph)" />', '<w:pStyle w:val="RefEntry" />', m.group(2)),
                 doc, count=1, flags=re.S)
    # the acknowledgment footnote on the title is marked with an asterisk, as in economics journals
    title = re.search(r'<w:pStyle w:val="Title" />.*?</w:p>', doc, flags=re.S)
    tn = re.search(r'<w:footnoteReference w:id="(\d+)" />', title.group(0)) if title else None
    if tn:
        fid = tn.group(1)
        doc = doc.replace(f'<w:footnoteReference w:id="{fid}" />',
                          f'<w:footnoteReference w:customMarkFollows="1" w:id="{fid}" /><w:t>*</w:t>', 1)
        fn = fonts(rd("word/footnotes.xml"))
        fn = re.sub(rf'(<w:footnote w:id="{fid}">.*?)<w:footnoteRef />', r"\1<w:t>*</w:t>", fn, count=1, flags=re.S)
        wr("word/footnotes.xml", fn)
    doc, ncap = tables(doc)

    # header (watermark) and footer (page n / N)
    wr("word/header1.xml", HEADER)
    wr("word/footer1.xml", FOOTER)
    os.makedirs(os.path.join(tmp, "word/_rels"), exist_ok=True)
    wr("word/_rels/header1.xml.rels", HEADER_RELS)
    os.makedirs(os.path.join(tmp, "word/media"), exist_ok=True)
    shutil.copy(EMBLEM, os.path.join(tmp, "word/media/yonsei_emblem.png"))
    rels = rd("word/_rels/document.xml.rels")
    if "rIdHeaderWM" not in rels:
        rels = rels.replace("</Relationships>",
                            '<Relationship Id="rIdHeaderWM" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml" />'
                            '<Relationship Id="rIdFooterPage" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml" /></Relationships>')
        wr("word/_rels/document.xml.rels", rels)
    assert doc.count("<w:sectPr>") == 1, "expected one section"
    doc = doc.replace("<w:sectPr>", '<w:sectPr><w:headerReference w:type="default" r:id="rIdHeaderWM" />'
                                    '<w:footerReference w:type="default" r:id="rIdFooterPage" />')
    doc = re.sub(r'<w:pgMar ([^/]*)/>', lambda m: "<w:pgMar " + m.group(1) + ('w:header="720" w:footer="720" w:gutter="0" '
                 if "w:footer" not in m.group(1) else "") + "/>", doc)
    if 'xmlns:r="' not in doc[:2000]:
        doc = doc.replace("<w:document ", '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
    wr("word/document.xml", doc)

    ct = rd("[Content_Types].xml")
    if 'Extension="png"' not in ct:
        ct = ct.replace("</Types>", '<Default Extension="png" ContentType="image/png" /></Types>')
    for part, kind in (("header1", "header"), ("footer1", "footer")):
        if f"/word/{part}.xml" not in ct:
            ct = ct.replace("</Types>", f'<Override PartName="/word/{part}.xml" ContentType="application/'
                                        f'vnd.openxmlformats-officedocument.wordprocessingml.{kind}+xml" /></Types>')
    wr("[Content_Types].xml", ct)

    # equations: STIX Two Math, the math companion of Times (Word needs a math font; it falls back to Cambria Math)
    se = rd("word/settings.xml")
    if "<m:mathPr>" not in se:
        se = re.sub(r"(<w:settings\b[^>]*)>", r'\1 xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">', se, count=1) \
            if 'xmlns:m="' not in se else se
        mp = '<m:mathPr><m:mathFont m:val="STIX Two Math" /></m:mathPr>'
        # schema order: m:mathPr comes right after w:rsids and before w:themeFontLang
        for anchor in ("<w:attachedSchema", "<w:themeFontLang", "<w:clrSchemeMapping", "<w:decimalSymbol", "</w:settings>"):
            if anchor in se:
                se = se.replace(anchor, mp + anchor, 1)
                break
        wr("word/settings.xml", se)

    out = path + ".tmp"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        first = "[Content_Types].xml"
        z.write(os.path.join(tmp, first), first)
        for root, _, files in os.walk(tmp):
            for f in files:
                full = os.path.join(root, f)
                arc = os.path.relpath(full, tmp)
                if arc != first:
                    z.write(full, arc)
    os.replace(out, path)
    shutil.rmtree(tmp)
    print(f"docx finished: {ncap} table captions bookmarked, footer n / N, watermark, table borders, Times New Roman")


if __name__ == "__main__":
    main(sys.argv[1])
