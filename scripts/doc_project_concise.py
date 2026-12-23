# -*- coding: utf-8 -*-
"""生成精简版猫系《喵护 MiaoCare》项目 Word：保留全部硬性证据，压缩叙述、表格与截图数量。"""
from pathlib import Path
import json
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx_kit import *
from doc_project import ASSETS, SHOTS, AGENT, RAG, WF, KB, PROMPT, shot

ROOT = Path(__file__).resolve().parent.parent
DELIV = ROOT / "deliverables"

def build_project(out_path=None):
    out_path = out_path or (DELIV / "喵护MiaoCare_宠物健康助手_项目文档.docx")
    B = DocBuilder("喵护 MiaoCare · 宠物健康助手智能体", "《人工智能技术》期末项目文档（精简版）", "循证 · 克制 · 有温度")
    doc = B.doc
    doc.core_properties.title = "宠物健康助手智能体「喵护 MiaoCare」项目文档（精简版）"
    doc.core_properties.subject = "人工智能技术课程期末项目文档"
    doc.core_properties.author = "喵护 MiaoCare 项目组"
    doc.core_properties.keywords = "宠物健康,犬猫,猫系,AIGC,智能体,RAG,Prompt工程,工作流,期末项目"
    doc.core_properties.comments = "截图来自本地真实运行；默认演示引擎，在线模型需自行配置 API 密钥。"

    # ───── 封面：单页、信息齐全 ─────
    B.spacer(1)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(5)
    set_run_font(p.add_run("ARTIFICIAL INTELLIGENCE  ·  FINAL PROJECT  «  2026  »"), 9.2, True, "B76489")
    B.image(ASSETS / "cover_banner.png", width_cm=B.content_width, caption=None)
    B.spacer(2)
    B.para("人工智能技术 · 期末考核项目文档", 12.2, True, TEAL, align="center", after=8)
    B.para("宠物健康助手智能体", 28, True, "3D2632", align="center", after=2, line=1.22)
    B.rich([("喵护 ", {"size": 23, "bold": True, "color": "A94870"}), ("MiaoCare", {"size": 23, "bold": True, "color": "A94870", "font": FONT_SERIF})], align="center", after=5)
    B.para("猫系循证健康咨询与就医分诊系统", 14.0, False, "7B5A69", align="center", after=10)
    B.para("·  ·  ·", 13, True, "E0A15B", align="center", after=8)
    meta_rows = [
        ("课程名称", "人工智能技术"),
        ("项目类型", "AIGC 应用实操 · 个人期末考核"),
        ("项目名称", "宠物健康助手智能体「喵护 MiaoCare」"),
        ("设计主题", "猫系「莓果奶咖」主题 · 专业覆盖家庭犬猫健康"),
        ("学生姓名 / 学号", "____________________"),
        ("班级 / 指导教师", "____________________"),
        ("提交日期", "2026 年 12 月"),
    ]
    mt = doc.add_table(rows=0, cols=2); mt.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_table_borders(mt); set_table_fixed(mt, [4.6, 9.4])
    for a, b in meta_rows:
        row = mt.add_row(); c0, c1 = row.cells
        set_cell_margins(c0, top=12, bottom=12, start=60, end=40); set_cell_margins(c1, top=12, bottom=12, start=40, end=60)
        p0 = c0.paragraphs[0]; p0.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        set_run_font(p0.add_run(a), 9.4, True, "9B6A7E")
        p1 = c1.paragraphs[0]
        set_run_font(p1.add_run(b), 9.8, a == "项目名称", "3D2C32" if a == "项目名称" else "5D4650")
    # ───── 摘要 ─────
    B.page_break()
    B.h1("项目摘要", page_break=False)
    B.para("「喵护 MiaoCare」是一个面向家庭犬猫的 Web 健康咨询与分诊智能体。界面采用猫系「莓果奶咖」主题：奶油底、莓果玫瑰主色、焦糖杏桃强调、深可可紫侧栏，配原创橘猫医生 IP、猫脸 logo/头像与水印；能力上以猫猫高频场景为入口，同时完整支持狗狗。", indent_first=0.74, line=1.75)
    B.para("系统以“先安全，再取信，后生成”为主线：路由先拦截越界和危险请求，急症优先；再检索私有知识库、校验证据，最后生成固定五栏的结构化回答并审计。内置演示引擎无需密钥即可运行；配置 OpenAI 兼容模型后可切换真实 LLM 生成，失败回退安全模板，规则护栏始终由本地掌握。", indent_first=0.74, line=1.75)
    B.para("规模：34 篇文献、115 个检索小节、19,026 字、15 项循证来源；10 节点、9 条连接；七章系统提示词 3166 字符、29 组口语同义词；51 项自动化测试全部通过。", indent_first=0.74, line=1.75)
    B.rich([("关键词：", {"bold": True, "color": TEAL_DEEP}), ("宠物健康；犬猫；猫系智能体；AIGC；RAG；Prompt 工程；工作流；就医分诊", {"color": INK_SOFT})], after=7, line=1.65)
    B.callout("交付与验证边界（如实说明）", [
        "已交付：可运行应用、自主知识库 TXT/Word/PDF、含真实截图的 Word 项目文档、测试记录与部署说明。",
        "当前环境未配置第三方 LLM API 密钥：界面截图是默认演示引擎（规则路由 + BM25 私有检索 + 结构化模板）的真实运行结果，不是真实大模型生成。在线 OpenAI 兼容链路已实现并以本地模拟响应验证，未用真实密钥做质量评测。",
        "公网发布需你的 Render / Railway / 云主机账号授权；代码与部署配置已就绪，未用本地地址冒充公开链接。"
    ], fill=AMBER_SOFT, border="E3B370", title_color="9A622C", icon="◇")
    B.para("阅读导航：01 需求与落实 → 02 设计与人设 → 03 技术架构 → 04 配置与运行实证 → 05 测试与真实对话 → 06 局限、部署与结论", 8.8, False, MUTED, before=6, after=0)

    # ───── 01 需求与实现映射 ─────
    B.h1("需求与实现映射", "01")
    B.para("目标不是做“会聊天的宠物百科”，而是做一名克制、可追溯、先分诊的健康咨询师：轻症给安全边界，急症第一时间升级，违规用药与偏方敢拒绝，不确定时不编造。下表把考核硬要求逐项对应到实现与证据。", indent_first=0.74, line=1.76)
    B.table(["考核硬要求", "落实内容与可见证据"], [
        ["科学饲养", "F01–F08 共 8 篇：幼犬/幼猫喂养断奶、成犬/成猫饮食饮水、老年养护、洗护毛发与环境运动、绝育围术期、孕产与难产；完整正文见知识库。"],
        ["疾病预防", "P01–P08 共 8 篇：幼宠核心免疫、成宠加强、疫苗反应、肠道驱虫、体外寄生虫、传染病与消毒、换季应激、新宠隔离与人宠共患。"],
        ["疾病辨别与就医", "T01–T18 共 18 篇：呕吐腹泻、幼宠高危、猫尿闭、犬胃扭转、皮肤/猫癣、耳/眼/呼吸、犬咳嗽、抽搐中暑外伤、中毒、安全用药、就医准备、家庭误区、便秘。"],
        ["专属知识库挂载", "TXT/Word/PDF 三格式同源；BM25 检索可单独调用与在页面验证；回答引用可回链到文档与具体小节；状态显示“已挂载”（图 4-1）。"],
        ["工作流开发", "10 节点、9 条连接：8 节点主链路 + 2 条安全分支；每次请求返回 Trace；在线失败自动回退（图 4-2、表 4-1）。"],
        ["人设与 Prompt 工程", "宠物健康咨询师「喵护」；config/system-prompt.txt 七章 3166 字符，固化范围、红旗、取信、多轮、JSON 与自检；temp 0.2（图 4-3）。"],
        ["结构化输出", "健康回答固定五栏、每栏 2–4 条；结论前置，含 urgency、summary、followups、citations、disclaimer；拒答为独立结构（图 5-1 至 5-5）。"],
        ["抗幻觉与安全", "仅引用本轮私有证据；证据不足给澄清且不伪造引用；剂量正则、五栏 Schema、急症地板、引用白名单、异常回退；急症只升不降。"],
        ["多轮与口语匹配", "最近 8 轮历史；抽取物种/年龄/体重/免疫/绝育；29 组口语同义扩展；幼猫呕吐 urgent → 补充未免疫/反复/萎靡 → emergency，并显示升级提示。"],
        ["部署与公开链接", "Node 内置模块零运行依赖；Dockerfile、render.yaml、.env.example 就绪；公网 HTTPS 链接待你的托管账号发布。"]
    ], [3.15, 13.85], font_size=8.2, header_size=8.7, first_col_bold=True)

    # ───── 02 设计 ─────
    B.h1("设计：猫系人设与安全优先", "02")
    B.para("品牌「喵护 MiaoCare」取“喵”的温度与“Care”的照护。猫系是体验主轴而不是能力上限：首页默认展示幼猫呕吐、百合中毒、尿路阻塞、幼猫疫苗四个猫猫场景，同时写明“先懂猫，也照顾狗狗”，知识库、路由与回答仍完整覆盖犬猫。", indent_first=0.74, line=1.75)
    B.bullets([
        ("角色：", "宠物健康咨询师，不是执业兽医；专业严谨、通俗易懂、有同理心；不夸大、不恐吓、不推销、不承诺治愈。"),
        ("六条安全原则：", "先安全再回答；证据优先于模型记忆；固定五栏才可执行；风险只升不降；拒答要给风险解释与安全替代；对不确定坦诚并就医。"),
        ("关键交互：", "右侧毛孩档案可编辑并显示服务端记忆；证据芯片点击查看原文与来源；右栏显示本轮路由/检索/生成/复核轨迹；猫尿闭红线常驻提醒。")
    ], size=9.0)
    B.image(shot("01_"), width_cm=11.2, caption="图 2-1  猫系「莓果奶咖」真实欢迎页：橘猫医生、猫脸图标、猫猫快捷入口与毛孩档案")

    # ───── 03 架构与流程 ─────
    B.h1("技术架构与关键算法", "03", page_break=False)
    B.para("采用交互层—编排层—能力层—数据配置层四层结构。前端为原生 HTML/CSS/ES Modules、无 CDN/外部字体；后端仅用 Node.js 内置 http/fs/crypto/fetch，无第三方运行依赖。规则护栏既是前置路由门，也是输出后的安全闸。", indent_first=0.74, line=1.74)
    B.image(ASSETS / "architecture.png", width_cm=15.8, caption="图 3-1  技术架构：规则护栏前置、私有知识取证、双引擎生成、安全复核与回退")
    B.h2("单次请求的 8 个阶段")
    B.table(["阶段", "实际处理、参数与兜底"], [
        ["01 输入预处理", "校验 message 为 1–1000 字，NFKC 全半角统一、去首尾空白；HTTP 请求体上限 32KB；空/超长/非法 JSON 给友好 400/413。"],
        ["02 记忆更新", "按 sessionId 取进程内会话（TTL 24h、最多 8 轮）；合并档案与主人自述；识别切换物种并清理旧年龄/体重/免疫等，防多宠串味。"],
        ["03 安全与意图路由", "越界/异宠/人类自我用药/角色劫持先拦；识别误食毒物、猫尿闭、GDV、呼吸窘迫、抽搐、中暑、重伤等红旗；急症优先于普通拒答，已误服人药转急诊。"],
        ["04 查询改写与检索", "口语同义扩展 29 组；中文 1/2/3-gram + 英文数字词元；BM25 k1=1.5、b=0.75，标题/关键词加权；候选 12 → Top 4；证据限制在问题域文献。"],
        ["05 证据门控", "minTopScore=1.2、至少命中 1 个有效词、最多 4 段注入；弱证据不编造，转安全分诊/澄清且 citations 可为空；按文档去重。"],
        ["06 结构化生成", "演示引擎用领域模板；在线模型注入系统提示词、档案、历史、知识片段，temperature 0.2、top_p 0.85、max_tokens 1800、response_format=json_object。"],
        ["07 安全复核", "校验 JSON 与五栏、每栏 2–4 条；具体 mg/kg/片·次·疗程正则守卫；急症地板强制 emergency 且摘要立即就医；引用白名单；不合格整条回退模板。"],
        ["08 输出与写回", "返回 reply + memory + trace + meta；写回最近回答、活动健康问题与主人自述；前端渲染分诊色卡、五栏、追问、依据与生成轨迹；错误不伪装为回答。"]
    ], [3.15, 13.85], font_size=8.05, header_size=8.5, first_col_bold=True)
    B.para("风险升级由年龄阶段 × 免疫状态 × 症状修饰词共同判断：识别“又吐两次”为反复，“吐了一次”保持单次；幼龄、未免疫、精神萎靡等风险叠加时提高级别，并在回答顶部显示“风险由‘尽快就医’升级为‘立即急诊’”。", 8.8, False, INK_SOFT, line=1.68, before=2)

    # ───── 04 配置实证 ─────
    B.h1("配置与运行实证", "04", page_break=False)
    B.para("以下均为真实运行页面，直接读取 config/、data/kb.json 与后端当前状态，不是示意图。", 9.2, False, INK_SOFT, after=2)
    B.h2("4.1 私有知识库：已挂载、可检索")
    B.para("34 篇文献切成 115 个小节（约 1.9 万字），每节保留文档 ID、标题、关键词、正文与来源；构建 data/kb.json 后启动即建立 BM25 内存索引。图为在知识库页面输入“猫尿闭”：T04《猫下泌尿道疾病与尿闭急症》§首先排除尿闭居首（99%），命中词高亮，右侧显示检索与挂载参数。", 8.95, False, INK_SOFT, line=1.7)
    B.image(shot("05_"), width_cm=14.8, caption="图 4-1  猫系知识库真实检索：34 篇 / 115 小节 / 19,026 字 / 15 来源，猫尿闭命中 T04")
    B.h2("4.2 工作流：10 节点、9 条连接")
    B.para("橙色虚线为越界/劫持的温和拒答分支，珊瑚虚线为违规用药/危险偏方拦截分支；两条分支不进入医学生成。", 8.95, False, INK_SOFT, line=1.68)
    B.image(shot("02_"), width_cm=14.8, caption="图 4-2  真实工作流画布：8 个主链路节点 + 2 个安全分支节点，页面显示 10 节点 / 9 连接 / 2 安全分支")
    B.table(["#  节点", "关键参数 / 作用（摘要，完整值见 config/workflow.json）"], [
        ["01 输入预处理", "maxInputChars=1000；NFKC 归一、去首尾空白；空输入返回引导；requestBodyLimit=32KB。"],
        ["02 会话记忆更新", "historyTurns=8；maxFacts=12；TTL=1440min；抽取物种/年龄/体重/免疫/绝育；新自述覆盖旧值。"],
        ["03 安全与意图路由", "红旗 > 误食 > 注入 > 越界/危险偏方 > 健康意图；contextCarry 记活动问题；failMode 宁保守不冒险。"],
        ["04 查询改写与私有检索", "contextRewrite=开启；BM25 k1=1.5/b=0.75；中文 1/2/3-gram+英文；候选 12→Top4；synonymGroups=29；限定问题域。"],
        ["05 证据门控与重排", "minTopScore=1.2；minMatchedTerms=1；topNForGeneration=4；按文档去重；弱证据转澄清/分诊，不注入模型。"],
        ["06 结构化回答生成", "demoModel=MiaoCare-Demo-RAG；live=LLM_API_KEY 存在时启用；temp 0.2/top_p 0.85/1800 tokens/json_object；固定五栏。"],
        ["07 安全复核与兜底", "Schema 校验；每栏 2–4 条；急症枚举不可降；剂量守卫拦 mg/kg、片/次、疗程等；非法输出整条回退并标记 fallback。"],
        ["08 输出与记忆写回", "返回 reply+memory+trace+meta；写回历史与自述；非诊断声明；最多 3 个关键追问；引用仅白名单。"],
        ["09 温和拒答（分支）", "非宠物/异宠/请求角色劫持等：不调用模型，说明服务范围并引回犬猫健康话题；urgency=guarded。"],
        ["10 风险拦截式拒答（分支）", "人药/抗生素/处方药用法用量、危险偏方等：不给方案，解释风险并给安全替代；已误食立即转 emergency 中毒流程。"]
    ], [3.35, 13.65], font_size=7.55, header_size=8.2, first_col_bold=True)
    B.h2("4.3 人设、Prompt 与模型参数")
    B.para("系统提示词分七章：角色与人设、服务范围与拒答、紧急情况优先、私有库使用与抗幻觉、多轮与上下文、结构化输出、回答前自检。核心红线：不给人药/抗生素/激素/镇静药剂量或疗程、不推荐偏方、不确诊；只输出合法 JSON；急症先结论、不先追问。完整原文见 config/system-prompt.txt 与应用 #/prompt 页面。", 8.95, False, INK_SOFT, line=1.7)
    B.image(shot("06_"), width_cm=14.4, caption="图 4-3  人设与提示词页：七章 3166 字符；右侧 temp 0.2、top_p 0.85、max_tokens 1800、json_object、最近 8 轮")
    B.para("双引擎：未配置 LLM_API_KEY 时为内置演示引擎（规则路由 + 私有检索 + 确定性模板）；配置后默认调用 OpenAI 兼容 /chat/completions（默认 deepseek-chat，可用 LLM_MODEL 覆盖）。密钥只从服务端环境变量读取，不写入页面、响应或日志；任何生成失败都回退同问题域模板，急症地板与剂量守卫仍生效。", 8.85, False, INK_SOFT, line=1.68)

    # ───── 05 测试与对话 ─────
    B.h1("测试与真实对话", "05", page_break=False)
    B.para("环境：Windows、Node.js v24.22.3、内置 node:test、默认演示模式。运行 npm test（或 node --test --test-isolation=none --test-reporter=spec tests/*.test.mjs）即可复现。", 8.95, False, INK_SOFT, line=1.68)
    B.table(["测试文件 / 组", "项数", "覆盖重点", "结果"], [
        ["retrieval.test.mjs", "9", "知识库统计与来源、BM25 排序、口语扩展、TopK、空查询、分节 ID", "9/9 PASS"],
        ["routing-safety.test.mjs", "15", "红旗急症、误食中毒、仅咨询 vs 已误食、人药/偏方拒答、范围与劫持、五栏结构、轻重分级、异宠边界", "15/15 PASS"],
        ["multiturn.test.mjs", "9", "事实抽取、病程不误抽、风险升级、话题/物种切换清理、会话隔离/重置、拒答后继续", "9/9 PASS"],
        ["llm.test.mjs", "12", "模式、Prompt、请求组装、JSON 容错、急症地板、剂量守卫、结构/HTTP 失败回退、密钥不泄露", "12/12 PASS"],
        ["api.test.mjs", "6", "首页与安全头、health/config、KB 搜索/详情/404、两轮 REST、非法输入、重置", "6/6 PASS"],
        ["合  计", "51", "pass 51 ｜ fail 0 ｜ skipped 0 ｜ cancelled 0", "100%"]
    ], [3.65, 1.0, 9.85, 2.5], font_size=7.95, header_size=8.35, first_col_bold=True, align_center_cols=[1, 3])
    B.table(["代表用例", "预期 → 实际结果"], [
        ["猫一直蹲猫砂尿不出来 / 干呕伴腹胀 / 误食百合 / 巧克力或人药", "立即急诊 → emergency：猫尿闭、GDV、中毒均直接就医；不建议按压腹部、催吐或喂牛奶油盐。"],
        ["成年犬吐一次精神好 → 幼猫吐一次精神尚可", "分级不是一律急诊 → observe vs urgent：幼龄升风险但不机械判急诊；截图 5-1。"],
        ["同会话补充“未打疫苗，又吐两次，趴着不动”", "沿用活动问题 → urgent 升 emergency；记忆新增未接种；显示升级提示；截图 5-2。"],
        ["大蒜驱虫等偏方 / 人药剂量、抗生素用法", "拒绝并解释风险 → 大蒜案 refusal/guarded、仅 T16；人药咨询不给方案，已误服转急诊。"],
        ["非宠物、异宠、角色劫持、信息不足", "范围外/劫持 → refusal 且在线 fetch 次数为 0；信息不足 → 保留五栏、不给诊断药名、引用为空。"],
        ["模拟在线模型降级急症 / 输出 mg/kg / 缺栏 / 非 JSON / HTTP 失败", "急症地板与剂量/Schema 校验拒绝，整条回退同领域模板；密钥不出现在响应；离线保持可用。"],
        ["空消息、1001 字、非法 JSON、未知 API", "400/400/400/404；错误可读、不泄露内部堆栈。"]
    ], [6.45, 10.55], font_size=7.9, header_size=8.3, first_col_bold=True)
    B.para("全部测试输出、24 条代表用例工作簿与 8 项发现并修复的问题见 deliverables/测试记录/。下方五张图是猫系界面的真实多轮与安全对话（演示模式）。", 8.65, False, MUTED, line=1.62, before=2)
    B.image(shot("08_"), width_cm=12.8, caption="图 5-1  真实首轮：三个月英短单次呕吐精神尚可 → 「尽快就医」；依据 T01/T03；右栏记住猫/三个月")
    B.image(shot("09_"), width_cm=12.8, caption="图 5-2  同会话补充未接种、又吐两次、趴着不动 → 显示升级提示，分诊升为「立即急诊」")
    B.image(shot("10_"), width_cm=12.8, caption="图 5-3  猫误食百合花（即使少量花粉）→ 猫肾毒性急症「立即急诊」，不等待、不催吐")
    B.image(shot("11_"), width_cm=12.8, caption="图 5-4  问大蒜驱虫 → 安全拦截 refusal：解释葱属溶血风险，给正规驱虫与误食急诊替代")
    B.image(shot("12_"), width_cm=12.8, caption="图 5-5  幼猫疫苗 → preventive 预防保健：猫三联首免/末针/加强时间窗，依据 P02/P03")

    # ───── 06 局限、部署与结论 ─────
    B.h1("局限、部署与结论", "06", page_break=False)
    B.h2("6.1 当前局限与改进")
    B.bullets([
        ("模型验证：", "未配置真实第三方 API Key；在线路径仅本地模拟验证协议与安全兜底，尚未评测真实模型的依从性、幻觉率与延迟。下一步接真实密钥，用兽医标注集评测。"),
        ("演示引擎：", "确定性规则+模板稳定可复现，但覆盖设计内常见问题；开放长尾或复杂多病种会保守澄清/建议就医，不能当完整诊疗能力。"),
        ("工程运维：", "会话仅存进程 Map（TTL 24h，重启清空）；无登录、限流、数据库与真实临床验证。公网发布前应加访问控制、监控、兽医审阅。")
    ], size=8.95)
    B.h2("6.2 运行与部署说明")
    B.code_block([
        "环境：Node.js ≥ 22（v24.22.3 验证），运行时零第三方依赖。",
        "npm start        # http://localhost:8787，默认演示模式，无需任何密钥",
        "npm test         # 51 项自动化测试；npm run build:kb 可从 content 重建 data/kb.json 与 TXT",
        "重建文档：python scripts/build_docs.py（可选；需 Python 文档依赖及 research/doc_assets 素材）",
        "可选在线模型：Copy-Item .env.example .env，填 LLM_API_KEY；LLM_BASE_URL 默认 https://api.deepseek.com，LLM_MODEL 默认 deepseek-chat；重启 npm start。",
        "云端：使用 Node 运行时/容器，Build 可选 npm run build:kb，Start npm start；服务读取平台 PORT 并监听 0.0.0.0，Dockerfile 与 render.yaml 已提供。"
    ], font_size=7.85)
    B.bullets([
        ("本地已运行验证：", "http://127.0.0.1:8787；源码目录见附录式路径 public/、src/、config/、content/、data/、tests/、deliverables/。"),
        ("公网链接状态：", "需你的 Render / Railway / 云主机账号创建服务后取得 HTTPS 地址；本交付明确待发布，未伪造链接。"),
        ("提交前：", "请在封面填写姓名、学号、班级、指导教师；上传本 Word、知识库三格式、完整交付包，并将平台生成的公开链接补到学习通；切勿提交 .env 真实密钥。")
    ], size=8.85)
    B.h2("6.3 结论")
    B.para("项目完成了从领域知识整理、Prompt 工程、工作流编排、前后端实现到自动测试与文档交付的闭环。对健康类 AIGC 应用而言，知道“不能说什么、何时必须让用户就医”与知道“该说什么”同样重要；猫系温度与循证克制可以同时成立。", indent_first=0.74, line=1.75)
    B.para("主要参考来源：WSAVA 2024 犬猫疫苗指南；AAHA 犬猫生命阶段与疫苗指南；CAPC 2025 寄生虫指南；ESCCAP 第 7 版；FDA；ASPCA 动物中毒控制中心；AVMA；Cornell Feline Health Center；Merck Veterinary Manual 等 15 项。详见知识库 PDF 的参考文献与各篇出处。", 8.3, False, MUTED, line=1.64, before=3, after=0)
    B.save(out_path)
    return out_path

if __name__ == "__main__":
    print(build_project())
