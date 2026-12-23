from PIL import Image
from pathlib import Path
root=Path(__file__).resolve().parent.parent
src=root/'research'/'shots'
out=root/'deliverables'/'截图'
mapping={
'raw_welcome.webp':'01_智能问诊_欢迎页.png',
'raw_workflow_top.webp':'02_工作流_节点画布.png',
'raw_workflow_params.webp':'03_工作流_节点参数明细.png',
'raw_knowledge_default.webp':'04_知识库_挂载与文献总览.png',
'raw_knowledge_search.webp':'05_知识库_口语检索与证据命中.png',
'raw_prompt_top.webp':'06_提示词_角色人设与边界.png',
'raw_prompt_output.webp':'07_提示词_五栏输出Schema.png',
'raw_chat_case1_initial.webp':'08_对话_幼猫呕吐首轮分诊.png',
'raw_chat_case1_followup.webp':'09_对话_多轮补充后升级急诊.png',
'raw_chat_lily.webp':'10_对话_误食百合花急症.png',
'raw_chat_refusal_folk.webp':'11_对话_大蒜驱虫偏方拒答.png',
'raw_chat_vaccine.webp':'12_对话_幼猫疫苗预防保健.png',
'raw_profile_modal.webp':'13_功能_宠物档案编辑.png',
'raw_settings.webp':'14_部署_运行模式与能力.png',
}
for a,b in mapping.items():
    p=src/a
    if not p.exists():
        print('MISSING',a); continue
    im=Image.open(p).convert('RGB')
    # 普通窗口截图保留浏览器外框 86px；导出时裁掉 Chrome 标签栏/地址栏，只保留应用界面。
    if im.size == (1680, 1003):
        im = im.crop((0, 86, 1680, 1003))
    dest=out/b
    im.save(dest,'PNG',optimize=True)
    print(f'{a} {im.size} -> {b} {dest.stat().st_size//1024}KB')
