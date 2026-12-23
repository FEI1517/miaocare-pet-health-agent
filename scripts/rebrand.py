from pathlib import Path
root=Path('.')
exts={'.mjs','.js','.json','.css','.html','.py','.md','.txt','.yaml','.yml','.example','.svg'}
# Dockerfile, .env.example too
files=[p for p in root.rglob('*') if p.is_file() and (p.suffix in exts or p.name in {'Dockerfile','.env.example','.gitignore'}) and 'research' not in p.parts and 'deliverables' not in p.parts and 'node_modules' not in p.parts]
repls=[('喵护 MiaoCare','喵护 MiaoCare'),('MiaoCare-Demo-RAG','MiaoCare-Demo-RAG'),('MIAOWCARE AI','MIAOWCARE AI'),('MIAOWCARE','MIAOWCARE'),('MiaoCare','MiaoCare'),('miaocare','miaocare'),('喵护','喵护')]
changed=[]
for p in files:
    try: s=p.read_text(encoding='utf-8')
    except Exception: continue
    orig=s
    for a,b in repls: s=s.replace(a,b)
    if s!=orig:
        p.write_text(s,encoding='utf-8',newline='\n')
        changed.append(str(p))
print('updated',len(changed)); print('\n'.join(changed))
