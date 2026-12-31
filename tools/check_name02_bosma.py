"""Check EN07 against Q19, the draft and optional local gazettes. No network calls."""
import argparse
from hashlib import sha256
from pathlib import Path
import re

from check_annex import INDEX, compact, table
from check_bibliography import OUT, ROOT, S00, SOURCE, read, require
from pdf_layers import groups, open_book, page_links, tables, text_lines

STEM = OUT.with_name("NAME-02-bosma")
Q19 = ROOT / "originals/research/F-1b1eeade522d.pdf"
HEADER = ("事项 二稿定位 原写法 对读键 地区与案号 主体 日期 日期所指 建议名或处理 证据所及 "
          "例外与限制 来源 原件定位 原件链接 字节 SHA256").split()
PARENT = "广州博冠光电科技股份有限公司"
OLD = "GUANGZHOU BOSMA IND. CO. LTD"
CORP = "Guangzhou Bosma Corp"
DOCS = {
    "Q19": "https://spdf.askci.com/831085-%E8%82%A1%E8%BD%AC%E4%B9%A6.pdf",
    "BO03": "https://pdf.dfcfw.com/pdf/H2_AN201407300006479728_1.pdf",
    "WIPO35": "https://www.wipo.int/edocs/madgdocs/en/2005/madrid_g_2005_35.pdf",
    "DK46": "https://tidender.dkpto.dk/tidende-arkiv/filer/vtid0546_161105.pdf",
    "WIPO04": "https://www.wipo.int/edocs/madgdocs/en/2006/madrid_g_2006_4.pdf",
    "WIPO39": "https://www.wipo.int/edocs/madgdocs/en/2007/madrid_g_2007_39.pdf",
    "MM05": "https://www.wipo.int/madrid/monitor/en/showData.jsp?ID=ROM.858180",
    "TSDR05": "https://tsdr.uspto.gov/#caseNumber=79013958&caseType=SERIAL_NO&searchType=statusSearch",
    "US12": "https://www.uspto.gov/web/trademarks/tmog/20121120_OG.pdf",
    "TSDR12": "https://tsdr.uspto.gov/#caseNumber=85598991&caseType=SERIAL_NO&searchType=statusSearch",
    "MM21": "https://www.wipo.int/madrid/monitor/en/showData.jsp?ID=ROM.1632040",
    "CA3617": "https://publications.gc.ca/collections/collection_2024/opic-cipo/RG42-2-71-3617-eng.pdf",
    "CIPO": "https://ised-isde.canada.ca/cipo/trademark-search/pdf/2152776?lang=eng",
}
# Date and purpose travel together. Keep the source jurisdiction and the number.
EVENTS = {
    "释义": ("Q19", 7, "中国主体", "2014-07", "披露月", PARENT),
    "内销": ("Q19", 77, "国内经营", "2014-07", "披露月", "博冠股份"),
    "外贸": ("Q19", 76, "合同署名", "2012-04-07", "销售合同日", "广州博冠光电仪器有限公司"),
    "境内一": ("Q19", 60, "中国 3597316", "2005-01-14", "表列期限起日", "博冠股份"),
    "境内二": ("BO03", 61, "中国 1630293", "2011-09-07", "表列期限起日", "博冠股份"),
    "国际自述": ("Q19", 62, "中国 3597316", "2014-07", "披露月", "博冠股份"),
    "原注册": ("WIPO35", 255, "国际 858180", "2005-07-04", "国际注册日", OLD),
    "基础号": ("WIPO35", 255, "中国 1630293", "2001-09-07", "(822) 基础注册日", "同件国际注册 (732) 栏所列主体"),
    "丹麦": ("DK46", 52, "丹麦 MP858180", "2005-07-04", "指定日及国际注册日", OLD),
    "美临时": ("WIPO04", 400, "国际 858180 · US", "2006-03-02", "公报出版日", "美国指定"),
    "美处置": ("WIPO39", 882, "国际 858180 · US", "2007-11-01", "公报出版日", "美国指定"),
    "美对号": ("TSDR05", 0, "美国 79013958", "2005-07-04", "美国卷宗所示申请日", "BOSMA · 国际 0858180"),
    "到期": ("MM05", 0, "国际 858180", "2015-07-04", "国际注册到期日", OLD),
    "美另案公告": ("US12", 528, "美国 85598991", "2012-11-20", "美国公告日", "GUANGZHOU BOSMA IND. CO.,LTD"),
    "美另案注册": ("TSDR12", 0, "美国 85598991", "2013-02-05", "注册日", "Guangzhou Bosma ind. Co.,Ltd"),
    "国际新案": ("MM21", 0, "国际 1632040", "2021-10-04", "国际注册日", CORP),
    "加公告": ("CA3617", 574, "加拿大 2152776", "2024-02-21", "公告日", CORP),
    "加注册": ("CIPO", 1, "加拿大 2152776", "2024-05-10", "加拿大注册日", CORP),
}

SECTIONS = {
    "MM05": ("Summary", "(822)", "Transaction History"),
    "MM21": ("Summary", "(732)", "(822)", "(832)"),
    "TSDR05": ("Prosecution History", "Section 66a"),
    "TSDR12": ("Date Cancelled", "Basis Information", "Current Owner"),
}
PROOFS = {
    "释义": ("博冠股份", CORP, "香港博冠"),
    "丹麦": ("BO01", "同案", "35/2005"),
    "内销": ("自有品牌 BOSMA", "198 家", "包销与经销"),
    "外贸": ("博冠仪器", "第 8 项", "未列品牌权属"),
    "境内一": ("序号 1", "2015-01-13"),
    "境内二": ("第 28 项", "2021-09-06", "7855451", "10642373"),
    "国际自述": ("美国", "没有国际号"),
    "原注册": ("(832)", "DK、US", "2005-10-06"),
    "基础号": ("858180", "(822)", "第 28 项"),
    "美临时": ("部分临时驳回", "858 180"),
    "美处置": ("全部拒绝保护", "4/2006", "不及其他美国申请"),
    "美对号": ("2006-09-07", "2007-09-12", "2015-07-04"),
    "到期": ("未续展", "2016-01-28"),
    "美另案公告": ("85-598,991", "2012-04-16", "望远镜"),
    "美另案注册": ("4285286", "Filed 66A", "2019-09-06"),
    "国际新案": ("48931327", "32462077", "中国 1630293"),
    "加公告": ("1632040", "折射镜"),
    "加注册": ("TMA1232230", "2023-03-13", "2024-01-24"),
}


def validate(rows, notes):
    s = {r["定位ID"]: r for r in read(S00)}
    annex, = (r for r in read(INDEX) if r["索引键"] == "EN07")
    refs = table("editorial/5a15a602fda7")[35:40]
    require(annex["定位ID"] == "B2-P126-L010" and
            annex["对读键"] == "、".join(r["模块"] + "/" + r["组号"] for r in refs), "EN07")
    q, = (r for r in read(OUT.with_name("price-sources.csv")) if r["键"] == "Q19")
    data = Q19.read_bytes()
    require((DOCS["Q19"], str(len(data)), sha256(data).hexdigest()) ==
            (q["网址"], q["响应字节"], q["SHA256"]), "Q19 / T07-C010")
    require([r["事项"] for r in rows] == list(EVENTS), "event order or count")
    docs = {}
    for r in rows:
        key = r["事项"]
        doc, pn, number, date, kind, holder = EVENTS[key]
        require(list(r) == HEADER and all(r[f] and r[f].strip() for f in HEADER[:-2]), key)
        expected = DOCS[doc] + (f"#page={pn}" if pn else "")
        require((r["来源"], r["地区与案号"], r["日期"], r["日期所指"], r["原件链接"]) ==
                (doc, number, date, kind, expected), key)
        if pn:
            require(re.search(rf"(?<![0-9]){pn}(?![0-9])", r["原件定位"]), key)
        else:
            require(all(a in r["原件定位"] for a in SECTIONS[doc]), key)
        loc = {"释义": "B2-P064-L007", "内销": "B2-P065-L001"}.get(key, "B2-P126-L010")
        require(r["二稿定位"] == loc and r["原写法"] in s[loc]["原文合行"], loc)
        if key in ("内销", "外贸"):
            require(r["原写法"] == ("自有品牌BOSMA" if key == "内销" else "按合同签约主体归属"), key)
        require(("Q19" if key == "释义" else "EN07") in r["对读键"].split("|"), key)
        evidence = r["建议名或处理"] + r["证据所及"] + r["例外与限制"]
        require(all(a in evidence for a in PROOFS[key]), key)
        require(r["主体"] == holder, key)
        size, digest = r["字节"], r["SHA256"]
        if pn and doc != "CIPO":
            require(size.isdecimal() and int(size) > 0 and re.fullmatch("[0-9a-f]{64}", digest), key)
            require(docs.setdefault(doc, (size, digest)) == (size, digest), doc)
        else:
            require(size == digest == "", key)
    require(docs["Q19"] == docs["BO03"] == (q["响应字节"], q["SHA256"]), "BO03")
    for term in ("商标按地区和注册号查", "自有品牌 BOSMA", "3597316", "1630293",
                 "858 180（4/2006）", "4285286", "1632040", "TMA1232230", "待他人复核"):
        require(term in notes, term)
    return s, docs

def check_pdf(source):
    groups_by_page = groups(source)
    with open_book() as doc:
        for n, j in [(64, 7), (65, 1), (126, 10)]:
            mark = f"B2-P{n:03d}-L{j:03d}"
            page, items = doc[n - 1], groups_by_page[n]
            lines = text_lines(page, items)
            if n == 126:
                cols = dict(tables(page, items, lines))[mark]
                require(len(cols) == 3, mark)
                text = "｜".join(cols)
            else:
                text = "".join(page.get_text(clip=rect) for rect in lines[mark])
            require(compact(text) == compact(source[mark]["原文合行"]), mark)
        bib = {r["首定位"]: r for r in read(OUT)}
        original = read(SOURCE)
        for n, j, row in [(151, 21, 1011), (151, 22, 1012), (151, 23, 1013), (152, 8, 1027)]:
            mark = f"B2-P{n:03d}-L{j:03d}"
            link = page_links(doc[n - 1], groups_by_page[n])[mark]["uri"]
            require(bib[mark]["原表行"] == str(row) and
                    link == bib[mark]["网址"] == original[row - 2]["原址"] == DOCS["Q19"], mark)


# These are recognition anchors, not transcriptions. Read the layouts as described in the note.
PAGES = {
    "Q19": {
        7: ("博冠股份、公司指" + PARENT, "博冠仪器指广州博冠光电仪器有限公司", "香港博冠指博冠企业有限公司"),
        13: (PARENT + "英文名称：" + CORP,),
        24: ("博冠股份经营运动光学研发设计和国内市场销售", "博冠仪器经营运动光学的国际贸易"),
        34: ("自有品牌“博冠BOSMA”",),
        59: ("①已注册商标",),
        60: ("1博冠股份博冠；BOSMA359731692005/01/14至2015/01/13",),
        61: ("24博冠股份BOSMA78554519", "28博冠股份博冠BOSMA163029392011/09/07至2021/09/06",
             "34博冠股份BOSMA106423739"),
        62: ("国际商标博冠股份就其境内注册号为3597316", "挪威、美国、韩国"),
        76: ("8销售合同博冠仪器Fujifilm", "观靶镜美元974,037.002012/4/7"),
        77: ("自有品牌“BOSMA”", "198家经销商"),
        80: ("包销与经销",),
    },
    "WIPO35": {1: ("October 6, 2005",),
               255: ("(151) 04.07.2005 858 180", "(732)" + OLD, "(561) BO GUAN",
                     "telescopes; binoculars", "(822) CN, 07.09.2001, 1630293", "(832) AU, DK", "858 181")},
    "DK46": {52: ("MP858180", "(800) Design. dato: 2005-07-04", OLD, "Klasse 09",
                  "telescopes; binoculars", "Gazette No.: 35/2005")},
    "WIPO04": {1: ("March 2, 2006",), 397: ("Partial provisional refusals of protection",),
               400: ("United States of America", "824 118 858 180 859 795", "869 193 869 479")},
    "WIPO39": {1: ("November 1, 2007",), 880: ("refused for all the goods and services requested",),
               882: ("United States of America", "858 180 (4/2006)", "the mark is protected for all")},
    "US12": {528: ("SN 85-598,991", "GUANGZHOU BOSMA", "FILED 4-16-2012", "SINE-WAVE", "TELESCOPES; BINOCULARS")},
    "CA3617": {574: ("2,152,776", "2024-02-21", "No. 3617 page 574", "International Registration Number 1632040",
                     "Applicant " + CORP, "Class 09", "refractors; telescopes")},
    "CIPO": {1: ("Application number 2152776", "Registration number TMA1232230",
                 "International Registration Number 1632040", "Registered Owner " + CORP),
             2: ("Total Provisional Refusal 2023-03-13", "Approved 2024-01-24",
                 "Advertised 2024-02-21", "Registered 2024-05-10")},
}


def check_file(code, data, docs):
    import pymupdf
    # A new CIPO printout can have different PDF metadata on every request.
    if code != "CIPO":
        require((str(len(data)), sha256(data).hexdigest()) == docs[code], code + " version")
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        if code == "CIPO":
            require(len(doc) == 2, "CIPO pages")
        for pn, terms in PAGES[code].items():
            page = doc[pn - 1]
            if (code, pn) == ("WIPO39", 882):
                w, h = page.rect.width, page.rect.height
                # The US list begins at bottom left and continues above the next heading at right.
                left = page.get_text(clip=(0, h * .72, w / 2, h))
                top = page.get_text(clip=(w / 2, 0, w, h * .21))
                require("United States of America" in left and "858180(4/2006)" in compact(top), "US columns")
            text = compact(page.get_text())
            for term in terms:
                require(compact(term) in text, (code, pn, term))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--pdf", action="store_true", help="Read draft paragraphs, EN07, four links and Q19")
    for key in PAGES:
        if key != "Q19":
            cli.add_argument("--" + key.lower(), type=Path, help="Local " + key + " PDF")
    args = cli.parse_args()
    src, versions = validate(read(STEM.with_suffix(".csv")), STEM.with_suffix(".md").read_text(encoding="utf8"))
    if args.pdf:
        check_pdf(src)
        check_file("Q19", Q19.read_bytes(), versions)
    for key in PAGES:
        copy = getattr(args, key.lower(), None)
        if copy:
            check_file(key, copy.read_bytes(), versions)
            print("Verified", key)
    print(f"PASS {len(EVENTS)} BOSMA rows, draft and Q19 pages={args.pdf}")
