# -*- coding: utf-8 -*-
"""从 data/kb.json 生成可提交的 Word 版《犬猫家庭健康与饲养专项知识库》。"""
from pathlib import Path
import json
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx_kit import *

ROOT = Path(__file__).resolve().parent.parent
DELIV = ROOT / "deliverables"
KB = json.loads((ROOT / "data" / "kb.json").read_text(encoding="utf8"))
ASSETS = ROOT / "research" / "doc_assets"

def build_knowledge(out_path=None):
    out_path = out_path or (DELIV / "知识库" / "犬猫家庭健康与饲养专项知识库_v1.0.docx")
    B = DocBuilder("犬猫家庭健康与饲养专项知识库 · 第 1.0 版", "喵护 MiaoCare · 私有知识库", "健康科普与分诊参考，不替代执业兽医")
    doc = B.doc
    doc.core_properties.title = KB["base"]["title"]
    doc.core_properties.subject = "喵护 MiaoCare 私有专项知识库 · 第 1.0 版"
    doc.core_properties.author = "喵护 MiaoCare 项目组"
    doc.core_properties.keywords = "犬猫,宠物健康,科学饲养,疾病预防,症状辨别,就医分诊,知识库"
    stats = KB["stats"]
    # ───────── 封面 ─────────
    B.spacer(0)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run_font(p.add_run("PRIVATE KNOWLEDGE BASE  ·  EVIDENCE-BASED PET CARE"), 9.2, True, "B76489")
    p.paragraph_format.space_after = Pt(4)
    B.image(ASSETS / "cover_banner.png", width_cm=15.2, caption=None)
    B.spacer(7)
    B.para("喵护 MiaoCare · 私有专项知识库", 12.2, True, TEAL, align="center", after=8)
    B.para("犬猫家庭健康与饲养", 26, True, "3D2632", align="center", after=0, line=1.22)
    B.para("专项知识库", 26, True, "3D2632", align="center", after=5, line=1.22)
    B.para("第 1.0 版  ·  学生自主整理  ·  可检索、可追溯、可提交", 11.6, False, "7B5A69", align="center", after=8)
    # 数据卡片
    card = doc.add_table(rows=2, cols=4)
    card.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(card)
    set_table_fixed(card, [4.0, 4.0, 4.0, 5.0])
    vals = [(str(stats["docs"]), "篇专项文献"), (str(stats["chunks"]), "个可检索小节"), (f"{stats['chars']:,}", "字整理正文"), (str(len(KB["sources"])), "项循证来源")]
    for i, (num, lab) in enumerate(vals):
        c0, c1 = card.cell(0, i), card.cell(1, i)
        shade(c0, "FDF2F6"); shade(c1, "FDF7F8")
        for c in (c0, c1):
            set_cell_margins(c, top=40, bottom=40, start=80, end=80); c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p0 = c0.paragraphs[0]; p0.alignment = WD_ALIGN_PARAGRAPH.CENTER; p0.paragraph_format.space_after = Pt(0)
        set_run_font(p0.add_run(num), 22, True, "A94870", font=FONT_SERIF)
        p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.CENTER; p1.paragraph_format.space_after = Pt(0)
        set_run_font(p1.add_run(lab), 9.4, False, "7B5A69")
    B.spacer(6)
    # 说明卡片
    info = doc.add_table(rows=0, cols=2); info.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(info); set_table_fixed(info, [3.0, 13.8])
    for a, b in [("组织方式", "科学饲养（F01–F08） · 疾病预防（P01–P08） · 疾病辨别与治疗指导（T01–T18）"), ("适用对象", "家庭犬、猫；养宠新手、多宠家庭与宠物健康科普学习者"), ("使用方式", "作为「喵护 MiaoCare」智能体挂载的检索知识库；也可供人工阅读学习"), ("编写日期", "2026 年 12 月 22 日")]:
        row = info.add_row(); c0, c1 = row.cells
        set_cell_margins(c0, top=28, bottom=28, start=60, end=40); set_cell_margins(c1, top=28, bottom=28, start=40, end=60)
        pp = c0.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT; set_run_font(pp.add_run(a), 9.4, True, "9B6A7E")
        pp = c1.paragraphs[0]; set_run_font(pp.add_run(b), 9.4, False, "5D4650")
    B.spacer(5)
    B.rich([
        ("重要声明　", {"size": 9.1, "bold": True, "color": "A65043"}),
        ("本知识库仅供健康科普与分诊参考，不能替代执业兽医面诊、诊断或处方；不提供人用药、抗生素、激素或处方药剂量与疗程，也不推荐偏方。宠物出现呼吸困难、抽搐、昏迷、尿闭、腹胀干呕、大出血或误食毒物时，请立即前往宠物急诊。", {"size": 9.1, "color": "604855"})
    ], before=8, after=5, line=1.6)
    # ───────── 编制说明 ─────────
    B.h1("编制说明与使用指南", page_break=False)
    B.para("本知识库围绕家庭犬猫的健康与饲养全场景编写。它不是外部资料的简单堆砌，而是先按考核三大模块搭建 34 个主题，再逐篇将权威指南和大学/学会科普转写为宠主能理解、能执行、又不会被误导的条目。每篇文献由关键词、摘要、若干带标题的小节和参考来源组成，既可人工阅读，也可被切分为检索小节。", indent_first=0.74, line=1.8)
    B.h2("编写原则")
    B.numbered([
        ("面向真实家庭场景：", "选材优先覆盖新手最常问的幼宠喂养与免疫、呕吐腹泻、猫尿闭、皮肤耳道、误食中毒、人药禁忌与就医准备，并特意照顾猫系主题，增加百合、葱属、猫癣、耳螨、泪痕、上呼吸道等猫科高频主题。"),
        ("证据优先：", "免疫程序参考 WSAVA 2024 与 AAHA；营养与生命阶段参考 WSAVA/AAHA；寄生虫参考 CAPC 与 ESCCAP；毒物参考 FDA、ASPCA、AVMA；疾病科普参考 Cornell Feline Health Center 与 Merck Veterinary Manual。"),
        ("红线优先于治疗：", "对急症与危险信号先写“立即就医/立即急诊”，不把家庭观察或药物置于红旗判断之前；不承诺治愈、不提供具体处方剂量。"),
        ("区分可能与确诊：", "使用“可能、需要排查、常见于”等表述，不凭主诉确诊；解释为什么需要兽医检查。"),
        ("人药与偏方零容忍：", "明确指出对乙酰氨基酚、布洛芬、阿司匹林、复方感冒药、抗生素、激素、镇静药的风险；大蒜、洋葱、精油、牙膏/香油、双氧水催吐等不作为治疗建议。")
    ], size=9.55)
    B.page_break()
    B.h2("版本与统计")
    B.table(["项目", "内容"], [
        ["知识库名称", "犬猫家庭健康与饲养专项知识库（私有检索库名：喵护 MiaoCare 专项知识库）"],
        ["版本 / 日期", "v1.0.0 · 2026-12-22"],
        ["规模", f"{stats['docs']} 篇文献 · {stats['chunks']} 个可检索小节 · 正文约 {stats['chars']:,} 字 · {len(KB['sources'])} 项参考来源"],
        ["模块构成", "宠物科学饲养 8 篇（F01–F08） · 疾病预防 8 篇（P01–P08） · 疾病辨别与治疗指导 18 篇（T01–T18）"],
        ["应用挂载", "构建为 data/kb.json 后由智能体自动加载；提供 TXT、Word、PDF 三种可提交格式，内容同源"],
        ["使用限制", "仅用于课程学习与健康科普；不替代执业兽医面诊、诊断、处方；紧急情况立即就医"]
    ], [3.0, 14.0], font_size=8.95, first_col_bold=True)
    B.h2("阅读与检索提示")
    B.bullets([
        ("读者：", "可直接在本 Word/PDF 中按 Ctrl+F 搜索“猫尿闭”“巧克力”“驱虫”“泪痕”“耳螨”等关键词；每篇文献的参考编号对应文末参考文献。"),
        ("智能体：", "线上检索时按小节切分，中文 1/2/3-gram BM25 结合标题/关键词加权与口语同义扩展；界面引用芯片显示文档编号、小节标题和相对相关度，点击可查看原文片段。"),
        ("更新：", "指南、法规或产品说明更新时，应先改源文献、核对引用，再重新生成检索库、TXT、Word 与 PDF，避免多格式内容不一致。")
    ], size=9.45)

    # ───────── 目录 ─────────
    B.h1("目  录", page_break=True)
    B.para("CONTENTS  ·  按“科学饲养—疾病预防—辨别与就医”三大模块编排", 9.2, True, TEAL, after=10)
    cat_colors = {"feed": "A94870", "prevent": "D18A35", "triage": "C65A54"}
    for cat in KB["stats"]["categories"]:
        cid = cat["id"]
        p = B.rich([("▍", {"size": 14, "bold": True, "color": cat_colors[cid]}), (cat["name"], {"size": 12.3, "bold": True, "color": TEAL_DEEP}), (f"　{cid.upper()}  ·  {cat['count']} 篇", {"size": 9.5, "color": MUTED})], before=8, after=3)
        for d in [x for x in KB["docs"] if x["category"] == cid]:
            B.rich([(f"{d['id']}　", {"size": 9.7, "bold": True, "color": cat_colors[cid], "font": "Consolas"}), (d["title"], {"size": 9.8, "color": INK_SOFT})], after=1.8, line=1.55)
    B.spacer(6)
    B.callout("检索入口", ["智能体已挂载 34 篇 / 115 个小节。知识库页面可直接输入“猫尿闭”“误食百合”“幼猫疫苗”等口语提问，查看命中的小节原文与相关度。"], fill=TEAL_SOFT, border="D19AB2", title_color=TEAL_DEEP, icon="✦")

    # ───────── 正文 ─────────
    src_keys = list(KB["sources"].keys())
    part_no = ["第一部分", "第二部分", "第三部分"]
    for ci, cat in enumerate(KB["stats"]["categories"]):
        cid = cat["id"]
        B.h1(cat["name"], part_no[ci])
        intro_map = {
            "feed": "本部分聚焦犬猫不同生命阶段的饮食、饮水、体重、洗护、环境、运动、绝育与孕产。科学饲养是疾病预防的第一道日常防线：全价均衡、少量多餐、合理饮水与体况管理，比任何“保健品”都更重要。",
            "prevent": "本部分围绕疫苗、驱虫、体外寄生虫、传染病、消毒、换季、应激与新宠隔离。预防的核心不是“多打针、多喂药”，而是按指南完成核心免疫、按风险选择驱虫、减少暴露并正确清洁环境。",
            "triage": "本部分覆盖从常见轻症到危及生命的红旗。每篇均先帮助读者识别是否需要立即就医，再说明常见原因、居家安全边界与禁忌。记住：线上咨询不能确诊或开处方，危险信号出现时应立即就诊。"
        }
        B.para(intro_map[cid], 10.0, False, INK_SOFT, indent_first=0.74, line=1.8, after=10)
        for di, doc_item in enumerate([x for x in KB["docs"] if x["category"] == cid]):
            if di > 0:
                # 篇间细虚线分隔
                sep = B.para("·  ·  ·", 9, False, "E4B8C4", align="center", before=7, after=3)
            p = doc.add_paragraph(style="Heading 2")
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(3)
            set_run_font(p.add_run(doc_item["id"] + "　"), 12.3, True, cat_colors[cid], font="Consolas")
            set_run_font(p.add_run(doc_item["title"]), 14.3, True, TEAL_DEEP)
            B.rich([("关键词  ", {"size": 8.3, "bold": True, "color": MUTED}), (" · ".join(doc_item["tags"]), {"size": 8.5, "color": "8C7480"})], after=4, line=1.55)
            # 摘要浅粉框
            t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_fixed(t, [B.content_width])
            cell = t.cell(0, 0)
            shade(cell, "FDF4F7")
            set_cell_margins(cell, top=85, bottom=85, start=130, end=120)
            set_cell_border(cell, left={"val": "single", "sz": 18, "color": "D7A0B7"}, top={"val": "single", "sz": 4, "color": "F7E7ED"}, bottom={"val": "single", "sz": 4, "color": "F7E7ED"}, right={"val": "single", "sz": 4, "color": "F7E7ED"})
            cp = cell.paragraphs[0]; cp.paragraph_format.space_after = Pt(0); cp.paragraph_format.line_spacing = 1.6
            set_run_font(cp.add_run("摘要　"), 8.9, True, TEAL)
            set_run_font(cp.add_run(doc_item["summary"]), 9.25, False, "604855")
            B.spacer(3)
            for si, sec in enumerate(doc_item["sections"]):
                hp = doc.add_paragraph(style="Heading 3")
                hp.paragraph_format.space_before = Pt(8 if si else 6); hp.paragraph_format.space_after = Pt(2)
                set_run_font(hp.add_run("▍"), 9.8, True, cat_colors[cid])
                set_run_font(hp.add_run(sec["heading"]), 11.1, True, "68414F" if cid == "feed" else ("95601F" if cid == "prevent" else "9D4C46"))
                for para_text in sec.get("text", []):
                    B.para(para_text, 9.72, False, INK_SOFT, indent_first=0.74, line=1.8, after=3.2)
                for bullet_text in sec.get("bullets", []):
                    bp = doc.add_paragraph()
                    pf = bp.paragraph_format
                    pf.left_indent = Cm(0.7); pf.first_line_indent = Cm(-0.35); pf.line_spacing = 1.72; pf.space_after = Pt(2.2)
                    set_run_font(bp.add_run("•  "), 9.5, True, cat_colors[cid])
                    set_run_font(bp.add_run(bullet_text), 9.55, False, INK_SOFT)
            refs = " ".join(f"[{src_keys.index(r)+1}]" for r in doc_item["refs"])
            B.para("参考来源：" + refs, 8.2, False, "A38B97", before=3, after=6, line=1.55)
    # ───────── 参考文献 ─────────
    B.h1("参考来源（参考文献）", "附")
    B.para("本知识库参考以下公开指南、大学科普与专业手册编写。网络资料具有时效性，具体以发布机构最新版本与当地法规为准；访问日期 2026-12-22。", 9.3, False, MUTED, after=5)
    for i, (key, s) in enumerate(KB["sources"].items(), 1):
        p = B.rich([(f"[{i}]  ", {"size": 9.2, "bold": True, "color": TEAL}), (s["title"], {"size": 9.6, "bold": True, "color": INK})], before=5, after=1, line=1.55)
        B.para(f"      {s['publisher']} · {s.get('year', '持续更新')} · {s['url']}", 8.1, False, "94808A", after=1, line=1.52)
        B.para("      用于：" + s["note"], 8.45, False, MUTED, after=3, line=1.55)
    B.save(out_path)
    return out_path

if __name__ == "__main__":
    print(build_knowledge())
