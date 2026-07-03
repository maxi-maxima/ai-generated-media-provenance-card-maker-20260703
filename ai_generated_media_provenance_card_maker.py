#!/usr/bin/env python
import argparse,json,pathlib,hashlib,datetime
def digest(path):
    p=pathlib.Path(path)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() and p.is_file() else 'not-computed-file-missing'
def main():
    ap=argparse.ArgumentParser(description='Make a provenance card for AI-generated media.'); ap.add_argument('manifest'); ap.add_argument('--out',default='PROVENANCE.md'); ns=ap.parse_args()
    data=json.loads(pathlib.Path(ns.manifest).read_text(encoding='utf-8')); asset=data.get('asset','unknown')
    md=['# AI Media Provenance Card','',f'- Asset: `{asset}`',f'- Generated/recorded: {data.get("date", datetime.date.today().isoformat())}',f'- Model/tool: {data.get("model","unknown")}',f'- License/rights: {data.get("license","unspecified")}',f'- SHA-256: `{digest(asset)}`','','## Prompt / creative brief',data.get('prompt','(not provided)'),'','## Source assets']
    for s in data.get('source_assets',[]): md.append(f'- {s}')
    md += ['', '## Edits', data.get('edited_by','none listed'), '', '## Disclosure', 'This card is intended to travel with the media so reviewers and publishers can see how it was produced.']
    pathlib.Path(ns.out).write_text('\n'.join(md)+'\n',encoding='utf-8'); print(f'wrote {ns.out}')
if __name__=='__main__': main()
