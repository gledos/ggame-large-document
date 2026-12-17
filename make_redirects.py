"""生成 gld.gledos.science 的跳转页。

2026-12-17 起，分站内容已合并进主站 ggame.gledos.science：
- APP侵害用户权益专项整治行动/ → punish/APP侵害用户权益专项整治行动/
- 游戏审批结果/ → allowlist/游戏审批结果/

本脚本按 moved.txt 里的旧路径，给每个旧页面生成一个跳转页（保留 #锚点），
另生成 index.html（跳到主站首页）和 404.html（按前缀猜新地址）。
用法：python3 make_redirects.py site
"""
from html import escape
import json
from pathlib import Path
from urllib.parse import quote
import sys

MAIN = "https://ggame.gledos.science/"
PREFIXES = {
    "APP侵害用户权益专项整治行动/": "punish/",
    "游戏审批结果/": "allowlist/",
}
ROOT = Path(__file__).resolve().parent

PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>页面已迁移 - 游戏和谐 Wiki</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace({url_js} + location.hash);</script>
</head>
<body>
<p>大型文档分站已合并进主站，本页已迁移到：<a href="{url}">{label}</a></p>
</body>
</html>
"""

NOT_FOUND = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>页面已迁移 - 游戏和谐 Wiki</title>
<meta name="robots" content="noindex">
<script>
var map = {prefixes};
var path = decodeURIComponent(location.pathname).replace(/^\\/+/, "").replace(/\\.md$/, ".html");
var target = "{main}";
for (var old in map) {{
  if (path.indexOf(old) === 0) {{ target = "{main}" + encodeURI(map[old] + path); break; }}
}}
location.replace(target + location.hash);
</script>
</head>
<body>
<p>大型文档分站已合并进主站，请前往 <a href="{main}">游戏和谐 Wiki</a>。</p>
</body>
</html>
"""


def new_url(old):
    for prefix, section in PREFIXES.items():
        if old.startswith(prefix):
            return MAIN + quote(section + old)
    raise SystemExit(f"不认识的旧路径：{old}")


def page(url, label):
    return PAGE.format(url=escape(url), url_js=json.dumps(url), label=escape(label))


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for line in (ROOT / "moved.txt").read_text(encoding="utf-8").splitlines():
        old = line.strip()
        if not old or old.startswith("#"):
            continue
        url = new_url(old)
        target = out / old
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(url, old), encoding="utf-8")
        count += 1
    (out / "index.html").write_text(page(MAIN, "游戏和谐 Wiki"), encoding="utf-8")
    prefixes = "{" + ", ".join(f'"{k}": "{v}"' for k, v in PREFIXES.items()) + "}"
    (out / "404.html").write_text(NOT_FOUND.format(prefixes=prefixes, main=MAIN), encoding="utf-8")
    (out / "CNAME").write_text("gld.gledos.science\n", encoding="utf-8")
    print(f"{count} 个跳转页 → {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "site")
