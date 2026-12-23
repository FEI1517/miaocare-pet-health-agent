# -*- coding: utf-8 -*-
"""生成项目文档使用的原创示意图（封面品牌图、技术架构图、测试分布图）。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "doc_assets"
OUT.mkdir(parents=True, exist_ok=True)

REG = "C:/Windows/Fonts/msyh.ttc"
BOLD = "C:/Windows/Fonts/msyhbd.ttc"

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)

def text(d, xy, s, size, fill, bold=False, anchor="la"):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)

def paw(d, cx, cy, s, fill, rotate=0):
    # 简洁爪印：四个趾垫 + 一个掌垫
    layer = Image.new("RGBA", (int(s*2.4), int(s*2.4)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    w, h = layer.size
    cx0, cy0 = w//2, h//2
    for dx, dy, r in [(-0.58, -0.22, 0.24), (-0.22, -0.58, 0.25), (0.22, -0.58, 0.25), (0.58, -0.22, 0.24)]:
        x, y = cx0 + dx*s, cy0 + dy*s
        rr = r*s
        ld.ellipse([x-rr, y-rr, x+rr, y+rr], fill=fill)
    ld.ellipse([cx0-0.55*s, cy0-0.05*s, cx0+0.55*s, cy0+0.72*s], fill=fill)
    if rotate:
        layer = layer.rotate(rotate, resample=Image.Resampling.BICUBIC, expand=False)
    return layer, (int(cx-w/2), int(cy-h/2))

def shadow_card(base, box, radius, fill, shadow_color=(22, 77, 66, 40), blur=16, offset=(0, 8)):
    x0, y0, x1, y1 = box
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([x0+offset[0], y0+offset[1], x1+offset[0], y1+offset[1]], radius=radius, fill=shadow_color)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(layer)
    ImageDraw.Draw(base).rounded_rectangle(box, radius=radius, fill=fill)

# ───────────────────────── 封面品牌图 ─────────────────────────
def cover_banner():
    W, H = 1800, 690
    # 优雅的深松石绿渐变
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = base.load()
    c1 = (39, 24, 34)
    c2 = (164, 60, 104)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)) + (255,)
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(base, "RGBA")
    decor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(decor, "RGBA")
    dd.ellipse([1180, -410, 1910, 320], fill=(255, 219, 158, 30))
    dd.ellipse([1350, 200, 1930, 780], outline=(180, 235, 215, 48), width=3)
    dd.ellipse([1340, 455, 1800, 915], fill=(232, 166, 86, 35))
    for i in range(6):
        for j in range(5):
            dd.ellipse([1105+i*26, 480+j*26, 1109+i*26, 484+j*26], fill=(197, 235, 222, 70))
    base.alpha_composite(decor)
    d = ImageDraw.Draw(base, "RGBA")
    # 点阵装饰
    for i in range(6):
        for j in range(5):
            d.ellipse([1105+i*26, 480+j*26, 1109+i*26, 484+j*26], fill=(197, 235, 222, 64))
    for cx, cy, s, angle, alpha in [(1450, 145, 75, -18, 118), (1540, 295, 42, 16, 90), (1310, 215, 34, -8, 72), (1390, 400, 26, 20, 68)]:
        layer, pos = paw(d, cx, cy, s, (250, 205, 136, alpha), angle)
        base.alpha_composite(layer, dest=pos)
    d = ImageDraw.Draw(base, "RGBA")
    # 品牌图标
    d.rounded_rectangle([92, 103, 183, 194], radius=24, fill=(247, 192, 115, 255))
    layer, pos = paw(d, 137, 148, 24, (61, 31, 45, 255), 0)
    base.alpha_composite(layer, dest=pos)
    d = ImageDraw.Draw(base, "RGBA")
    text(d, (208, 112), "喵护", 64, (255, 250, 236), True)
    text(d, (370, 132), "MIAOWCARE  AI", 27, (244, 195, 126), True)
    d.rounded_rectangle([208, 230, 664, 278], radius=24, fill=(46, 25, 37, 255), outline=(242, 174, 196, 145), width=2)
    d.ellipse([228, 249, 240, 261], fill=(248, 200, 128, 255))
    text(d, (253, 242), "宠物健康咨询师 · 循证分诊智能体", 24, (255, 241, 216), False)
    text(d, (96, 358), "循证养宠，", 92, (255, 250, 238), True)
    text(d, (96, 472), "分清轻重缓急。", 92, (255, 250, 238), True)
    d.line([(98, 613), (560, 613)], fill=(246, 190, 108, 170), width=3)
    text(d, (98, 625), "不靠猜测下结论 · 每一条建议都有据可查", 28, (247, 213, 207), False)
    # 右上品牌小字
    text(d, (W-96, 64), "PET HEALTH  /  CLINICAL TRIAGE  /  AI AGENT", 20, (247, 206, 194), True, "ra")
    base.convert("RGB").save(OUT / "cover_banner.png", optimize=True)

# ───────────────────────── 技术架构图 ─────────────────────────
def architecture():
    W, H = 1800, 1080
    base = Image.new("RGBA", (W, H), (248, 246, 240, 255))
    d = ImageDraw.Draw(base, "RGBA")
    # 标题
    d.ellipse([70, 53, 84, 67], fill=(229, 161, 75, 255))
    text(d, (98, 44), "TECHNICAL ARCHITECTURE", 24, (28, 131, 116), True)
    text(d, (68, 86), "从一句口语，到一条有依据的安全建议", 50, (23, 60, 55), True)
    text(d, (69, 153), "规则护栏前置 · 私有知识取证 · 结构化生成 · 可审计回退", 26, (104, 126, 118), False)
    # 右侧标签
    d.rounded_rectangle([1372, 98, 1730, 152], radius=27, fill=(232, 244, 239, 255), outline=(201, 227, 217, 255), width=2)
    text(d, (1551, 125), "零密钥可演示 · 双引擎适配", 24, (24, 116, 101), True, "mm")

    # 第 1 层：交互层
    shadow_card(base, (64, 215, 1736, 315), 26, (14, 74, 66, 255), shadow_color=(14, 74, 66, 60), blur=16, offset=(0, 8))
    d = ImageDraw.Draw(base, "RGBA")
    d.rounded_rectangle([88, 239, 231, 291], radius=14, fill=(247, 190, 112, 255))
    text(d, (160, 265), "交互层", 28, (20, 66, 59), True, "mm")
    text(d, (265, 246), "喵护 Web 问诊工作台", 33, (255, 251, 239), True)
    for i, s in enumerate(["快捷场景", "宠物档案", "多轮对话", "证据溯源", "配置可视化"]):
        x = 770 + i * 182
        d.rounded_rectangle([x, 248, x + 160, 288], radius=20, fill=(255, 255, 255, 24), outline=(112, 191, 174, 110), width=1)
        text(d, (x + 80, 268), s, 21, (202, 237, 228), False, "mm")

    # 箭头
    def down_arrow(x, y0, y1, color=(30, 137, 119, 255)):
        d.line([(x, y0), (x, y1-10)], fill=color, width=4)
        d.polygon([(x-9, y1-15), (x+9, y1-15), (x, y1)], fill=color)
    down_arrow(900, 319, 365)
    down_arrow(900, 640, 690)
    down_arrow(900, 962, 1000)

    # 第 2 层：编排层
    shadow_card(base, (64, 369, 1736, 638), 28, (255, 253, 248, 255), shadow_color=(22, 77, 66, 34), blur=18, offset=(0, 9))
    d = ImageDraw.Draw(base, "RGBA")
    text(d, (96, 392), "编排层", 30, (18, 120, 105), True)
    text(d, (232, 397), "Agent 工作流引擎  ·  src/agent.mjs", 24, (112, 135, 125), False)
    d.rounded_rectangle([1470, 386, 1706, 430], radius=22, fill=(232, 244, 239, 255))
    text(d, (1588, 408), "单请求可审计 Trace", 21, (24, 115, 100), True, "mm")
    steps = [
        ("01", "输入预处理", "NFKC · 限长1000字"),
        ("02", "会话记忆", "抽取 · 合并主人自述"),
        ("03", "安全路由", "红旗 / 越界 / 偏方"),
        ("04", "私有检索", "BM25 · 候选12 → Top4"),
        ("05", "证据门控", "阈值1.2 · 低证据澄清"),
        ("06", "结构化生成", "五栏 JSON · 引用溯源"),
        ("07", "安全复核", "急症不降级 · 剂量守卫"),
        ("08", "写回输出", "回复 + Trace + 追问"),
    ]
    start_x, y, w, gap, h = 92, 455, 188, 15, 142
    palette = [(222, 243, 235), (222, 243, 235), (255, 238, 210), (222, 243, 235), (236, 241, 247), (222, 243, 235), (255, 233, 226), (246, 232, 203)]
    inks = [(18, 112, 98), (18, 112, 98), (158, 99, 24), (18, 112, 98), (63, 101, 145), (18, 112, 98), (177, 68, 52), (135, 89, 26)]
    for i, (num, title, sub) in enumerate(steps):
        x = start_x + i * (w + gap)
        d.rounded_rectangle([x, y, x+w, y+h], radius=18, fill=(251, 250, 245, 255), outline=(221, 235, 229, 255), width=2)
        d.rounded_rectangle([x+13, y+12, x+57, y+45], radius=10, fill=palette[i])
        text(d, (x+35, y+29), num, 18, inks[i], True, "mm")
        d.ellipse([x+w-34, y+23, x+w-22, y+35], fill=(81, 158, 139, 255))
        text(d, (x+13, y+62), title, 25, (24, 66, 58), True)
        # 小字可能略长，自动缩小
        fs = 18 if len(sub) <= 16 else 16
        text(d, (x+13, y+101), sub, fs, (104, 127, 117), False)
        if i < len(steps) - 1:
            ax = x + w + 2
            ay = y + h // 2
            d.line([(ax, ay), (ax+gap-6, ay)], fill=(53, 158, 138), width=3)
            d.polygon([(ax+gap-8, ay-5), (ax+gap-8, ay+5), (ax+gap, ay)], fill=(53, 158, 138))
    # 分支说明
    d.rounded_rectangle([92, 610, 622, 630], radius=8, fill=(246, 205, 152, 40))

    # 第 3 层：三张能力卡
    cards = [
        ((64, 694, 582, 958), "规则护栏", "先安全，再回答", ["急症红旗规则 · 风险可升级不可降级", "人药/抗生素/偏方 → 拦截并给替代", "输出剂量守卫 · Schema 校验兜底"], (218, 243, 234), (18, 112, 97), "shield"),
        ((628, 694, 1172, 958), "私有知识库", "答案有出处，不靠模型记忆", ["34 篇文献 · 115 个可检索小节", "中文 1/2/3-gram + BM25（k1=1.5）", "29 个口语同义词组 · Top-4 证据注入"], (226, 241, 247), (48, 105, 139), "book"),
        ((1218, 694, 1736, 958), "生成适配器", "离线可演示，在线可扩展", ["演示引擎：领域模板 + 确定性路由", "在线模型：OpenAI 兼容 JSON Object", "失败自动回退 · 密钥只存服务端环境变量"], (253, 239, 214), (145, 94, 29), "spark"),
    ]
    for (x0, y0, x1, y1), title, sub, bullets, soft, ink, kind in cards:
        shadow_card(base, (x0, y0, x1, y1), 24, (255, 253, 248, 255), shadow_color=(22, 77, 66, 26), blur=14, offset=(0, 7))
        d = ImageDraw.Draw(base, "RGBA")
        d.rounded_rectangle([x0+16, y0, x1-16, y0+7], radius=4, fill=ink)
        d.rounded_rectangle([x0+23, y0+25, x0+78, y0+80], radius=17, fill=soft)
        # 简洁图标
        ic = (x0+50, y0+52)
        if kind == "shield":
            d.polygon([(ic[0], ic[1]-15), (ic[0]+13, ic[1]-10), (ic[0]+13, ic[1]+1), (ic[0]+8, ic[1]+10), (ic[0], ic[1]+15), (ic[0]-8, ic[1]+10), (ic[0]-13, ic[1]+1), (ic[0]-13, ic[1]-10)], outline=ink, width=3)
            d.line([(ic[0]-6, ic[1]), (ic[0]-1, ic[1]+5), (ic[0]+7, ic[1]-5)], fill=ink, width=3)
        elif kind == "book":
            d.rounded_rectangle([ic[0]-14, ic[1]-14, ic[0]+14, ic[1]+14], radius=3, outline=ink, width=3)
            d.line([(ic[0]-7, ic[1]-14), (ic[0]-7, ic[1]+14)], fill=ink, width=2)
            d.line([(ic[0], ic[1]-5), (ic[0]+8, ic[1]-5)], fill=ink, width=2)
        else:
            d.line([(ic[0], ic[1]-15), (ic[0]+4, ic[1]-4), (ic[0]+15, ic[1]), (ic[0]+4, ic[1]+4), (ic[0], ic[1]+15), (ic[0]-4, ic[1]+4), (ic[0]-15, ic[1]), (ic[0]-4, ic[1]-4), (ic[0], ic[1]-15)], fill=ink, width=2)
        text(d, (x0+96, y0+27), title, 34, (24, 64, 58), True)
        text(d, (x0+96, y0+68), sub, 22, ink, True)
        for j, b in enumerate(bullets):
            yy = y0 + 119 + j * 43
            d.ellipse([x0+29, yy+10, x0+39, yy+20], fill=ink)
            text(d, (x0+52, yy), b, 23, (74, 100, 91), False)

    # 第 4 层：数据与配置
    shadow_card(base, (64, 1004, 1736, 1064), 18, (236, 243, 238, 255), shadow_color=(22, 77, 66, 12), blur=8, offset=(0, 4))
    d = ImageDraw.Draw(base, "RGBA")
    text(d, (96, 1034), "数据与配置", 24, (35, 90, 79), True, "lm")
    items = ["config/system-prompt.txt", "config/workflow.json", "config/agent.config.json", "data/kb.json → 34篇 / 115小节", "进程内会话记忆（TTL 24h）"]
    x = 260
    for it in items:
        tw = d.textlength(it, font=font(21))
        d.rounded_rectangle([x, 1019, x+tw+28, 1052], radius=16, fill=(255, 255, 255, 190), outline=(206, 224, 216, 255), width=1)
        text(d, (x+14, 1035), it, 21, (48, 92, 82), False, "lm")
        x += int(tw) + 44
    base.convert("RGB").save(OUT / "architecture.png", optimize=True)

# ───────────────────────── 测试分布图 ─────────────────────────
def test_chart():
    W, H = 1600, 650
    base = Image.new("RGBA", (W, H), (255, 253, 248, 255))
    d = ImageDraw.Draw(base)
    text(d, (70, 52), "自动化测试通过分布", 44, (24, 62, 55), True)
    text(d, (70, 116), "Node.js 内置测试运行器  ·  共 51 项，全部通过（pass 51 / fail 0）", 25, (111, 132, 122), False)
    d.rounded_rectangle([1128, 62, 1530, 113], radius=25, fill=(229, 245, 238, 255), outline=(198, 227, 216, 255), width=2)
    text(d, (1329, 87), "通过率  100%", 27, (23, 123, 106), True, "mm")
    rows = [("知识库与 BM25 检索", 9), ("安全路由、红旗与拒答", 15), ("多轮记忆与会话升级", 9), ("Prompt 与在线模型适配", 12), ("HTTP 服务与 REST API", 6)]
    y = 188
    maxw = 930
    colors = [(46, 152, 132), (229, 155, 68), (68, 136, 174), (118, 126, 194), (219, 107, 88)]
    for i, (label, val) in enumerate(rows):
        text(d, (70, y+9), label, 28, (55, 83, 74), True)
        x0 = 490
        d.rounded_rectangle([x0, y+3, x0+maxw, y+35], radius=16, fill=(237, 240, 234, 255))
        ww = int(maxw * val / 15)
        d.rounded_rectangle([x0, y+3, x0+ww, y+35], radius=16, fill=colors[i])
        text(d, (x0+ww+18, y+19), f"{val} 项", 27, colors[i], True, "lm")
        y += 80
    text(d, (70, H-44), "覆盖：检索排序、同义扩展、急症/拒答、结构化约束、记忆抽取与切换、模型失败回退、剂量守卫、引用校验、接口校验。", 22, (120, 138, 129), False)
    base.convert("RGB").save(OUT / "test_summary.png", optimize=True)

def catify_palette(path):
    """将插画中的松石绿像素统一映射为猫系莓果/可可紫，保留杏桃、琥珀、珊瑚与蓝紫点色。"""
    im = Image.open(path).convert("RGB")
    hsv = np.array(im.convert("HSV"), dtype=np.float32)
    h = hsv[..., 0] * 360.0 / 255.0
    s = hsv[..., 1] / 255.0
    v = hsv[..., 2] / 255.0
    mask = (h >= 105) & (h <= 200) & (s > 0.008)
    dark = v < 0.33
    light = v > 0.84
    mid = ~(dark | light)
    s2 = s.copy()
    v2 = v.copy()
    h2 = h.copy()
    s2[dark] = s[dark] * 0.46
    v2[dark] = np.minimum(1, v[dark] * 0.99 + 0.006)
    s2[light] = s[light] * 0.76
    v2[light] = np.minimum(1, v[light] + 0.017)
    s2[mid] = s[mid] * 0.70
    v2[mid] = np.minimum(0.80, v[mid] + 0.145 * np.minimum(1, s[mid]) * 1.08)
    h2[mask] = 337 + (h[mask] - 160) * 0.08
    hsv[..., 0][mask] = h2[mask] / 360.0 * 255.0
    hsv[..., 1][mask] = np.clip(s2[mask], 0, 1) * 255.0
    hsv[..., 2][mask] = np.clip(v2[mask], 0, 1) * 255.0
    out = Image.fromarray(np.clip(hsv, 0, 255).astype(np.uint8), mode="HSV").convert("RGB")
    out.save(path, optimize=True)

if __name__ == "__main__":
    cover_banner()
    architecture()
    test_chart()
    for name in ("architecture.png", "test_summary.png"):
        catify_palette(OUT / name)
    print("illustrations generated (cat palette):", [p.name for p in OUT.glob("*.png")])
