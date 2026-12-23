# -*- coding: utf-8 -*-
"""打包课程最终提交物：仅包含运行源码、文档、截图与测试记录，不包含密钥、缓存或研发草稿。"""
from pathlib import Path
import zipfile
ROOT = Path(__file__).resolve().parent.parent
ZIP = ROOT / "deliverables" / "喵护MiaoCare_完整交付包.zip"
ALLOWED_ROOT = ["README.md", "package.json", ".env.example", ".gitignore", "Dockerfile", "render.yaml"]
DIRS = ["src", "public", "config", "content", "data", "tests"]
SCRIPTS = ["build-kb.mjs", "build_docs.py", "doc_knowledge.py", "doc_project.py", "doc_project_concise.py", "docx_kit.py", "export_screenshots.py", "make_illustrations.py", "package_delivery.py"]
def add(z, p, rel):
    z.write(p, "喵护MiaoCare/" + str(rel).replace("\\", "/"))
def main():
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=7) as z:
        for name in ALLOWED_ROOT:
            p = ROOT / name
            if p.exists(): add(z, p, name)
        for d in DIRS:
            for p in sorted((ROOT / d).rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and not p.name.startswith("."):
                    add(z, p, p.relative_to(ROOT))
        for name in SCRIPTS:
            p = ROOT / "scripts" / name
            if p.exists(): add(z, p, Path("scripts") / name)
        for p in sorted((ROOT / "deliverables").rglob("*")):
            if p.is_file() and p.resolve() != ZIP.resolve() and "__pycache__" not in p.parts:
                add(z, p, p.relative_to(ROOT))
        for rel in ["research/doc_assets/cover_banner.png", "research/doc_assets/architecture.png", "research/doc_assets/test_summary.png", "research/test-output.txt"]:
            p = ROOT / rel
            if p.exists(): add(z, p, rel)
    print("zip:", ZIP, "bytes:", ZIP.stat().st_size)
if __name__ == "__main__":
    main()
