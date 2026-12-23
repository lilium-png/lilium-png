from pathlib import Path
import base64
import re

root = Path(__file__).resolve().parents[2]
avatar = root / 'assets' / 'avatar.png'
if not avatar.exists():
    raise SystemExit('assets/avatar.png not found')
data_uri = 'data:image/png;base64,' + base64.b64encode(avatar.read_bytes()).decode('ascii')
for name in ('hero-light.svg', 'hero-dark.svg'):
    path = root / 'assets' / name
    text = path.read_text(encoding='utf-8')
    updated, count = re.subn(r'href="data:image/[^"]+"', lambda _: f'href="{data_uri}"', text, count=1)
    if count != 1:
        raise SystemExit(f'avatar image not found in {name}')
    if updated != text:
        with path.open('w', encoding='utf-8', newline='') as f:
            f.write(updated)
        print(f'updated {name}')
    else:
        print(f'{name} already uses repository avatar')
