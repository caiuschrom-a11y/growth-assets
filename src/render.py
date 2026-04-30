"""Render a growth-asset to a single static HTML page suitable for
Cloudflare Pages / Netlify / Vercel.

Page structure:
  <h1> + form
  Result placeholder (filled via JS on submit)
  Explainer (above-the-fold for SEO)
  Mediavine ad slot
  Affiliate link block
"""

from __future__ import annotations

import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .generators import GrowthAsset

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ asset.title }}</title>
<meta name="description" content="{{ asset.description }}">
<style>
  body{font-family:-apple-system,BlinkMacSystemFont,sans-serif;max-width:680px;margin:0 auto;padding:24px;color:#111;line-height:1.6}
  h1{font-size:28px;margin-bottom:8px}
  form{background:#f7f7f7;padding:18px;border-radius:8px;margin:18px 0}
  label{display:block;margin-top:10px;font-size:14px;color:#555}
  input{width:100%;padding:8px;font-size:16px;border:1px solid #ccc;border-radius:4px;margin-top:4px}
  button{margin-top:14px;padding:10px 20px;background:#2563eb;color:#fff;border:0;border-radius:4px;font-size:16px;cursor:pointer}
  .result{background:#ecfdf5;border:1px solid #10b981;padding:12px;border-radius:6px;margin-top:16px;display:none}
  .result.show{display:block}
  .ad-slot{margin:32px 0;min-height:90px;background:#f0f0f0;text-align:center;padding:12px;color:#aaa;font-size:13px}
</style>
</head><body>
<h1>{{ asset.h1 }}</h1>
<p>{{ asset.description }}</p>

<form id="calc-form" onsubmit="event.preventDefault();calc()">
{% for inp in asset.inputs %}
  <label>{{ inp.label }}{% if inp.prefix %} ({{ inp.prefix }}){% endif %}{% if inp.suffix %} ({{ inp.suffix }}){% endif %}
    <input id="{{ inp.name }}" type="number" step="any" value="{{ inp.default }}">
  </label>
{% endfor %}
  <button type="submit">Calculate</button>
</form>

<div id="result" class="result"></div>

<div class="ad-slot" id="mediavine-ad-slot-1">[ ad slot — Mediavine code goes here ]</div>

<div>{{ explainer_html | safe }}</div>

<div class="ad-slot" id="mediavine-ad-slot-2">[ ad slot 2 ]</div>

<script>
const inputs = {{ inputs_json | safe }};
async function calc() {
  const args = {};
  for (const i of inputs) args[i.name] = parseFloat(document.getElementById(i.name).value);
  // POST to a tiny serverless function that calls the Python calculator
  // (Or compile the Python to JS at build time for fully-static.)
  const r = await fetch('/api/{{ asset.slug }}', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(args)});
  const data = await r.json();
  const el = document.getElementById('result');
  el.innerHTML = Object.entries(data).map(([k,v]) =>
    `<div><strong>${k.replace(/_/g,' ')}:</strong> ${v}</div>`).join('');
  el.classList.add('show');
}
</script>
</body></html>
"""


def render_page(asset: GrowthAsset, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    html = (
        Environment(autoescape=select_autoescape(["html"]))
        .from_string(PAGE_TEMPLATE)
        .render(
            asset=asset,
            inputs_json=json.dumps(asset.inputs),
            explainer_html=asset.explainer_md.replace("\n\n", "</p><p>").replace("##", "<h2>") + "</p>",
        )
    )
    out = out_dir / f"{asset.slug}.html"
    out.write_text(html, encoding="utf-8")
    return out
