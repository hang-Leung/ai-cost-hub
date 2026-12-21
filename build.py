"""Zero-dependency Python 3.11 Static Site Generator for AIStackCalc."""

from __future__ import annotations

import html
import json
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
STATIC_DIR = ROOT / "static"
DIST_DIR = ROOT / "dist"

UI = {
    "en": {
        "lang_code": "en",
        "other_lang": "zh",
        "other_label": "繁體中文",
        "home": "Calculator",
        "tools": "Tools",
        "compare": "Comparisons",
        "services": "B2B Services",
        "b2b_demo_btn": "View Packages & Live Demo →",
        "hero_badge": "100% Free Client-Side Calculator · EN / 繁中",
        "hero_title": "Stop Overpaying for AI & Automation Tools",
        "hero_desc": "Compare real monthly costs across OpenAI, Gemini, Claude, Make, Zapier, n8n, ElevenLabs, and HeyGen—and find cheaper alternatives instantly.",
        "calc_title": "Interactive AI & Automation Stack Cost Calculator",
        "slider_llm": "LLM API Volume (Million Tokens / mo)",
        "slider_auto": "Automation Tasks / Operations / mo",
        "slider_media": "AI Video / Voiceover Minutes / mo",
        "stat_baseline": "Typical Stack (OpenAI + Zapier + HeyGen)",
        "stat_optimized": "Optimized Low-Cost Stack",
        "stat_save": "Estimated Yearly Savings",
        "col_tool": "Tool",
        "col_cat": "Category",
        "col_est": "Est. Monthly Cost",
        "col_action": "Link",
        "b2b_badge": "Done-For-You B2B Automation",
        "b2b_title": "Want to cut your company's AI & workflow costs by 50%+?",
        "b2b_desc": "We build fixed-price WhatsApp/IG AI lead bots, automated content pipelines, and n8n/Make workflows for HK & Taiwan SMEs.",
        "b2b_btn": "Book Free 15-Min Audit →",
        "featured_tools": "All 16 AI & Automation Tools",
        "popular_compares": "Popular Head-to-Head Comparisons",
        "pros": "Pros",
        "cons": "Cons",
        "free_tier": "Free Tier",
        "best_for": "Best For",
        "visit_official": "Try Official Site →",
        "see_alts": "See Free & Cheaper Alternatives",
        "verdict": "Quick Verdict",
        "key_diffs": "Key Differences",
        "alts_title_tpl": "Best Free & Cheaper Alternatives to {name} (2026)",
        "alts_desc_tpl": "Compare cheaper and free alternatives to {name} with transparent monthly pricing.",
        "disclosure": "Affiliate Disclosure: Some links on this site are affiliate links. If you subscribe through them, we may earn a commission at no extra cost to you.",
    },
    "zh": {
        "lang_code": "zh-Hant",
        "other_lang": "en",
        "other_label": "English",
        "home": "成本計算機",
        "tools": "AI 工具庫",
        "compare": "方案對比",
        "services": "B2B 自動化服務",
        "b2b_demo_btn": "查看方案與互動 Demo →",
        "hero_badge": "100% 免費純前端計算機 · 支援 HKD / TWD / USD",
        "hero_title": "別再為 AI 與自動化工具多花冤枉錢",
        "hero_desc": "一鍵比較 OpenAI、Gemini、Claude、Make、Zapier、n8n、ElevenLabs 與 HeyGen 真實月費，立即找出節省高達 80% 的替代方案。",
        "calc_title": "互動式 AI 與自動化成本計算機",
        "slider_llm": "每月 AI 模型用量（百萬 Tokens）",
        "slider_auto": "每月自動化執行次數（Tasks / Ops）",
        "slider_media": "每月 AI 配音／影片生成分鐘數",
        "stat_baseline": "常見高價組合 (OpenAI + Zapier + HeyGen)",
        "stat_optimized": "精明省錢組合",
        "stat_save": "預計每年節省金額",
        "col_tool": "工具名稱",
        "col_cat": "類別",
        "col_est": "預估月費",
        "col_action": "連結",
        "b2b_badge": "香港／台灣中小企 B2B 自動化代工",
        "b2b_title": "想幫公司節省 50% 以上 AI 成本並落地自動化流程？",
        "b2b_desc": "提供固定報價 WhatsApp/IG 24 小時 AI 覆客預約、短片內容自動化 SOP 及 n8n/Make 企業流程建置。",
        "b2b_btn": "免費預約 15 分鐘評估 →",
        "featured_tools": "全部 16 個 AI 與自動化工具定價分析",
        "popular_compares": "熱門工具一對一深度對比",
        "pros": "優點",
        "cons": "缺點",
        "free_tier": "免費額度",
        "best_for": "最適合對象",
        "visit_official": "前往官網試用 →",
        "see_alts": "查看免費／更省錢替代方案",
        "verdict": "一句話結論",
        "key_diffs": "核心差異",
        "alts_title_tpl": "2026 最佳 {name} 免費與省錢替代方案",
        "alts_desc_tpl": "詳細比較比 {name} 更划算或免費的 AI 與自動化替代工具，附真實月費對比。",
        "disclosure": "聯盟行銷聲明：本站部分連結為合作夥伴推薦連結，經連結訂閱我們可能獲得分潤，絕不會增加您的任何費用。",
    },
}


def load_json(name: str):
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def write_html(rel_path: str, content: str) -> None:
    target = DIST_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def b2b_banner(lang: str, cfg: dict) -> str:
    t = UI[lang]
    return f"""
    <section class="b2b-banner">
      <div>
        <span class="badge badge-green">{html.escape(t['b2b_badge'])}</span>
        <h2 style="margin:4px 0 8px;">{html.escape(t['b2b_title'])}</h2>
        <p class="muted" style="margin:0; max-width:620px;">{html.escape(t['b2b_desc'])}</p>
      </div>
      <div style="display:flex; gap:10px; flex-wrap:wrap;">
        <a class="btn btn-outline" href="/{lang}/services/">{html.escape(t['b2b_demo_btn'])}</a>
        <a class="btn btn-green" href="{html.escape(cfg['b2bBookingUrl'])}" target="_blank" rel="noopener noreferrer">{html.escape(t['b2b_btn'])}</a>
      </div>
    </section>
    """


def render_layout(
    *,
    lang: str,
    rel_route: str,
    title: str,
    description: str,
    body_html: str,
    cfg: dict,
    extra_head: str = "",
    extra_scripts: str = "",
) -> str:
    t = UI[lang]
    other = t["other_lang"]
    base_url = cfg["baseUrl"].rstrip("/")
    canonical = f"{base_url}/{lang}/{rel_route}".rstrip("/") + "/"
    alt_en = f"{base_url}/en/{rel_route}".rstrip("/") + "/"
    alt_zh = f"{base_url}/zh/{rel_route}".rstrip("/") + "/"
    switch_href = f"/{other}/{rel_route}".replace("//", "/")

    return f"""<!DOCTYPE html>
<html lang="{t['lang_code']}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="google-site-verification" content="0UR4dY3hEoDSfSZ4aADcwcZ0Eus8LluhwTu15DAwLWc" />
  <title>{html.escape(title)} | {html.escape(cfg['siteName'])}</title>
  <meta name="description" content="{html.escape(description)}" />
  <link rel="canonical" href="{html.escape(canonical)}" />
  <link rel="alternate" hreflang="en" href="{html.escape(alt_en)}" />
  <link rel="alternate" hreflang="zh-Hant" href="{html.escape(alt_zh)}" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(description)}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{html.escape(canonical)}" />
  <link rel="stylesheet" href="/assets/style.css" />
  {extra_head}
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="/{lang}/">AIStack<span>Calc</span></a>
      <nav class="nav-controls">
        <a class="pill-btn" href="/{lang}/">{html.escape(t['home'])}</a>
        <a class="pill-btn" href="/{lang}/#tools">{html.escape(t['tools'])}</a>
        <a class="pill-btn" href="/{lang}/#comparisons">{html.escape(t['compare'])}</a>
        <a class="pill-btn" href="/{lang}/services/">{html.escape(t['services'])}</a>
        <select id="currency-select" class="currency-select" aria-label="Currency">
          <option value="USD">USD ($)</option>
          <option value="HKD">HKD (HK$)</option>
          <option value="TWD">TWD (NT$)</option>
        </select>
        <a class="pill-btn" href="{html.escape(switch_href)}">{html.escape(t['other_label'])}</a>
      </nav>
    </div>
  </header>

  <main class="container">
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <p style="margin:0 0 8px;"><strong>{html.escape(cfg['siteName'])}</strong> — {html.escape(cfg['tagline'][lang])}</p>
      <p style="margin:0 0 8px;">{html.escape(t['disclosure'])}</p>
      <p style="margin:0;">© {date.today().year} {html.escape(cfg['siteName'])} · <a href="{html.escape(cfg['b2bBookingUrl'])}">{html.escape(t['b2b_btn'])}</a></p>
    </div>
  </footer>

  {extra_scripts}
  <script src="/assets/calculator.js" defer></script>
</body>
</html>
"""


def build() -> int:
    cfg = load_json("site-config.json")
    affiliates = load_json("affiliates.json")
    tools = load_json("tools.json")
    comparisons = load_json("comparisons.json")
    tools_by_slug = {t["slug"]: t for t in tools}

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(STATIC_DIR / "assets", DIST_DIR / "assets")

    sitemap_urls: list[str] = []
    base_url = cfg["baseUrl"].rstrip("/")

    # Root bilingual selector/redirect page
    root_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="google-site-verification" content="0UR4dY3hEoDSfSZ4aADcwcZ0Eus8LluhwTu15DAwLWc" />
  <title>{html.escape(cfg['siteName'])} — AI & Automation Cost Calculator</title>
  <meta http-equiv="refresh" content="0; url=/zh/" />
  <link rel="stylesheet" href="/assets/style.css" />
</head>
<body>
  <main class="container hero" style="text-align:center; padding-top:80px;">
    <h1>AIStack<span style="color:var(--accent)">Calc</span></h1>
    <p class="lead" style="margin:0 auto 24px;">Choose your language / 請選擇語言</p>
    <div style="display:flex; gap:14px; justify-content:center;">
      <a class="btn" href="/zh/">繁體中文（香港／台灣）</a>
      <a class="btn btn-outline" href="/en/">English (Global)</a>
    </div>
  </main>
</body>
</html>
"""
    write_html("index.html", root_html)

    for lang in ("en", "zh"):
        t = UI[lang]

        # 1. Home page with interactive calculator
        tool_cards = []
        for tool in tools:
            tool_cards.append(
                f"""
                <div class="card" style="margin-bottom:0;">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                    <h3 style="margin:0;"><a href="/{lang}/tools/{tool['slug']}/">{html.escape(tool['name'])}</a></h3>
                    <span class="badge" style="margin:0;">{html.escape(tool['category'].upper())}</span>
                  </div>
                  <p class="muted" style="font-size:0.9rem; margin:10px 0;">{html.escape(tool['summary'][lang])}</p>
                  <div style="display:flex; gap:10px; flex-wrap:wrap;">
                    <a class="pill-btn" href="/{lang}/tools/{tool['slug']}/">{html.escape(t['tools'])}</a>
                    <a class="pill-btn" href="/{lang}/alternatives/{tool['slug']}/">{html.escape(t['see_alts'])}</a>
                  </div>
                </div>
                """
            )

        comp_links = "".join(
            f'<a class="tag-link" href="/{lang}/compare/{c["pair"]}/">{html.escape(tools_by_slug[c["toolA"]]["name"])} vs {html.escape(tools_by_slug[c["toolB"]]["name"])}</a>'
            for c in comparisons
        )

        embedded_data = json.dumps(
            {"tools": tools, "affiliates": affiliates, "lang": lang},
            ensure_ascii=False,
        )

        home_body = f"""
        <section class="hero">
          <span class="badge">{html.escape(t['hero_badge'])}</span>
          <h1>{html.escape(t['hero_title'])}</h1>
          <p class="lead">{html.escape(t['hero_desc'])}</p>
        </section>

        <section id="ai-cost-calculator" class="card">
          <h2 style="margin-top:0;">{html.escape(t['calc_title'])}</h2>
          <div class="calc-grid">
            <div class="slider-group">
              <div class="slider-header">
                <label for="slider-llm">{html.escape(t['slider_llm'])}</label>
                <span id="val-llm" class="slider-val">10M</span>
              </div>
              <input id="slider-llm" type="range" min="1" max="100" step="1" value="10" />
            </div>
            <div class="slider-group">
              <div class="slider-header">
                <label for="slider-auto">{html.escape(t['slider_auto'])}</label>
                <span id="val-auto" class="slider-val">10,000</span>
              </div>
              <input id="slider-auto" type="range" min="1000" max="100000" step="1000" value="10000" />
            </div>
            <div class="slider-group">
              <div class="slider-header">
                <label for="slider-media">{html.escape(t['slider_media'])}</label>
                <span id="val-media" class="slider-val">30</span>
              </div>
              <input id="slider-media" type="range" min="0" max="200" step="5" value="30" />
            </div>
          </div>

          <div class="summary-strip">
            <div class="stat-box">
              <div class="stat-label">{html.escape(t['stat_baseline'])}</div>
              <div id="stat-baseline" class="stat-num">$0</div>
            </div>
            <div class="stat-box">
              <div class="stat-label">{html.escape(t['stat_optimized'])}</div>
              <div id="stat-optimized" class="stat-num">$0</div>
            </div>
            <div class="stat-box highlight">
              <div class="stat-label">{html.escape(t['stat_save'])}</div>
              <div id="stat-yearly-save" class="stat-num" style="color:var(--accent-2);">$0</div>
            </div>
          </div>

          <div style="overflow-x:auto;">
            <table class="compare-table">
              <thead>
                <tr>
                  <th>{html.escape(t['col_tool'])}</th>
                  <th>{html.escape(t['col_cat'])}</th>
                  <th>{html.escape(t['col_est'])}</th>
                  <th>{html.escape(t['col_action'])}</th>
                </tr>
              </thead>
              <tbody id="calc-results-body"></tbody>
            </table>
          </div>
        </section>

        {b2b_banner(lang, cfg)}

        <section id="tools" style="margin-top:32px;">
          <h2>{html.escape(t['featured_tools'])}</h2>
          <div class="grid-3">{''.join(tool_cards)}</div>
        </section>

        <section id="comparisons" class="card" style="margin-top:32px;">
          <h2 style="margin-top:0;">{html.escape(t['popular_compares'])}</h2>
          <div class="tag-list">{comp_links}</div>
        </section>
        """

        write_html(
            f"{lang}/index.html",
            render_layout(
                lang=lang,
                rel_route="",
                title=cfg["tagline"][lang],
                description=t["hero_desc"],
                body_html=home_body,
                cfg=cfg,
                extra_scripts=f"<script>window.__AISTACK_DATA__ = {embedded_data};</script>",
            ),
        )
        sitemap_urls.append(f"{base_url}/{lang}/")

        # 2. Tool detail pages (16 * 2 = 32)
        for tool in tools:
            aff_url = affiliates.get(tool["slug"], {}).get("url", "#")
            pros_li = "".join(f"<li>{html.escape(p)}</li>" for p in tool["pros"][lang])
            cons_li = "".join(f"<li>{html.escape(c)}</li>" for c in tool["cons"][lang])
            alt_links = "".join(
                f'<a class="tag-link" href="/{lang}/tools/{a}/">{html.escape(tools_by_slug[a]["name"])}</a>'
                for a in tool["alternatives"]
                if a in tools_by_slug
            )
            related_comps = "".join(
                f'<a class="tag-link" href="/{lang}/compare/{c["pair"]}/">{html.escape(tools_by_slug[c["toolA"]]["name"])} vs {html.escape(tools_by_slug[c["toolB"]]["name"])}</a>'
                for c in comparisons
                if tool["slug"] in (c["toolA"], c["toolB"])
            )

            faq_ld = json.dumps(
                {
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [
                        {
                            "@type": "Question",
                            "name": f"Does {tool['name']} have a free tier?" if lang == "en" else f"{tool['name']} 有沒有免費版？",
                            "acceptedAnswer": {"@type": "Answer", "text": tool["freeTier"][lang]},
                        },
                        {
                            "@type": "Question",
                            "name": f"Who is {tool['name']} best for?" if lang == "en" else f"{tool['name']} 最適合哪類用戶使用？",
                            "acceptedAnswer": {"@type": "Answer", "text": tool["bestFor"][lang]},
                        },
                    ],
                },
                ensure_ascii=False,
            )

            tool_body = f"""
            <section class="hero">
              <span class="badge">{html.escape(tool['category'].upper())}</span>
              <h1>{html.escape(tool['name'])} — {'Pricing & Review (2026)' if lang == 'en' else '2026 定價與實測分析'}</h1>
              <p class="lead">{html.escape(tool['summary'][lang])}</p>
              <div style="margin-top:18px; display:flex; gap:12px; flex-wrap:wrap;">
                <a class="btn" href="{html.escape(aff_url)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])}</a>
                <a class="btn btn-outline" href="/{lang}/alternatives/{tool['slug']}/">{html.escape(t['see_alts'])}</a>
              </div>
            </section>

            <section class="summary-strip">
              <div class="stat-box">
                <div class="stat-label">{'Base Monthly Price' if lang == 'en' else '基本月費'}</div>
                <div class="stat-num" data-usd="{tool['monthlyBaseUsd']}">${tool['monthlyBaseUsd']}</div>
              </div>
              <div class="stat-box">
                <div class="stat-label">{html.escape(tool['unitLabel'][lang])}</div>
                <div class="stat-num" data-usd="{tool['unitPriceUsd']}">${tool['unitPriceUsd']}</div>
              </div>
              <div class="stat-box">
                <div class="stat-label">{html.escape(t['free_tier'])}</div>
                <div style="margin-top:6px; font-size:0.95rem;">{html.escape(tool['freeTier'][lang])}</div>
              </div>
            </section>

            <section class="grid-2">
              <div class="card">
                <h2 style="margin-top:0;">{html.escape(t['pros'])}</h2>
                <ul class="pros">{pros_li}</ul>
              </div>
              <div class="card">
                <h2 style="margin-top:0;">{html.escape(t['cons'])}</h2>
                <ul class="cons">{cons_li}</ul>
              </div>
            </section>

            <section class="card">
              <h2 style="margin-top:0;">{html.escape(t['best_for'])}</h2>
              <p>{html.escape(tool['bestFor'][lang])}</p>
              <h3>{html.escape(t['see_alts'])}</h3>
              <div class="tag-list">{alt_links}</div>
              {f'<h3 style="margin-top:18px;">{html.escape(t["compare"])}</h3><div class="tag-list">{related_comps}</div>' if related_comps else ''}
            </section>

            {b2b_banner(lang, cfg)}
            """

            write_html(
                f"{lang}/tools/{tool['slug']}/index.html",
                render_layout(
                    lang=lang,
                    rel_route=f"tools/{tool['slug']}/",
                    title=f"{tool['name']} Pricing & Alternatives" if lang == "en" else f"{tool['name']} 收費計算與替代方案",
                    description=tool["summary"][lang],
                    body_html=tool_body,
                    cfg=cfg,
                    extra_head=f'<script type="application/ld+json">{faq_ld}</script>',
                ),
            )
            sitemap_urls.append(f"{base_url}/{lang}/tools/{tool['slug']}/")

        # 3. Alternatives pages (16 * 2 = 32)
        for tool in tools:
            alt_tools = [tools_by_slug[a] for a in tool["alternatives"] if a in tools_by_slug]
            rows = []
            for a in alt_tools:
                aff_url = affiliates.get(a["slug"], {}).get("url", "#")
                rows.append(
                    f"""
                    <tr>
                      <td><a href="/{lang}/tools/{a['slug']}/"><strong>{html.escape(a['name'])}</strong></a></td>
                      <td data-usd="{a['monthlyBaseUsd']}">${a['monthlyBaseUsd']}</td>
                      <td>{html.escape(a['freeTier'][lang])}</td>
                      <td><a class="btn btn-outline" href="{html.escape(aff_url)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])}</a></td>
                    </tr>
                    """
                )

            alt_title = t["alts_title_tpl"].format(name=tool["name"])
            alt_desc = t["alts_desc_tpl"].format(name=tool["name"])

            alt_body = f"""
            <section class="hero">
              <span class="badge badge-green">{'2026 Cost-Saving Guide' if lang == 'en' else '2026 省錢替代指南'}</span>
              <h1>{html.escape(alt_title)}</h1>
              <p class="lead">{html.escape(alt_desc)}</p>
            </section>

            <section class="card" style="overflow-x:auto;">
              <table class="compare-table">
                <thead>
                  <tr>
                    <th>{html.escape(t['col_tool'])}</th>
                    <th>{'Base / mo' if lang == 'en' else '基本月費'}</th>
                    <th>{html.escape(t['free_tier'])}</th>
                    <th>{html.escape(t['col_action'])}</th>
                  </tr>
                </thead>
                <tbody>{''.join(rows)}</tbody>
              </table>
            </section>

            {b2b_banner(lang, cfg)}
            """

            write_html(
                f"{lang}/alternatives/{tool['slug']}/index.html",
                render_layout(
                    lang=lang,
                    rel_route=f"alternatives/{tool['slug']}/",
                    title=alt_title,
                    description=alt_desc,
                    body_html=alt_body,
                    cfg=cfg,
                ),
            )
            sitemap_urls.append(f"{base_url}/{lang}/alternatives/{tool['slug']}/")

        # 4. Head-to-head comparison pages (32 * 2 = 64)
        for comp in comparisons:
            ta = tools_by_slug[comp["toolA"]]
            tb = tools_by_slug[comp["toolB"]]
            aff_a = affiliates.get(ta["slug"], {}).get("url", "#")
            aff_b = affiliates.get(tb["slug"], {}).get("url", "#")
            diffs_li = "".join(f"<li>{html.escape(d)}</li>" for d in comp["keyDiffs"][lang])

            comp_title = (
                f"{ta['name']} vs {tb['name']} (2026): Cost & Feature Comparison"
                if lang == "en"
                else f"{ta['name']} vs {tb['name']}（2026 實測對比：哪個更划算？）"
            )

            comp_body = f"""
            <section class="hero">
              <span class="badge">{html.escape(t['compare'])}</span>
              <h1>{html.escape(ta['name'])} vs {html.escape(tb['name'])}</h1>
              <p class="lead">{html.escape(comp['verdict'][lang])}</p>
            </section>

            <section class="card">
              <h2 style="margin-top:0;">{html.escape(t['key_diffs'])}</h2>
              <ul>{diffs_li}</ul>
            </section>

            <section class="card" style="overflow-x:auto;">
              <table class="compare-table">
                <thead>
                  <tr>
                    <th>{'Metric' if lang == 'en' else '比較項目'}</th>
                    <th>{html.escape(ta['name'])}</th>
                    <th>{html.escape(tb['name'])}</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td>{'Base Monthly Cost' if lang == 'en' else '基本月費'}</td>
                    <td data-usd="{ta['monthlyBaseUsd']}">${ta['monthlyBaseUsd']}</td>
                    <td data-usd="{tb['monthlyBaseUsd']}">${tb['monthlyBaseUsd']}</td>
                  </tr>
                  <tr>
                    <td>{'Unit Rate' if lang == 'en' else '按量計費'}</td>
                    <td><span data-usd="{ta['unitPriceUsd']}">${ta['unitPriceUsd']}</span> ({html.escape(ta['unitLabel'][lang])})</td>
                    <td><span data-usd="{tb['unitPriceUsd']}">${tb['unitPriceUsd']}</span> ({html.escape(tb['unitLabel'][lang])})</td>
                  </tr>
                  <tr>
                    <td>{html.escape(t['free_tier'])}</td>
                    <td>{html.escape(ta['freeTier'][lang])}</td>
                    <td>{html.escape(tb['freeTier'][lang])}</td>
                  </tr>
                  <tr>
                    <td>{html.escape(t['best_for'])}</td>
                    <td>{html.escape(ta['bestFor'][lang])}</td>
                    <td>{html.escape(tb['bestFor'][lang])}</td>
                  </tr>
                  <tr>
                    <td>{html.escape(t['col_action'])}</td>
                    <td><a class="btn" href="{html.escape(aff_a)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])}</a></td>
                    <td><a class="btn" href="{html.escape(aff_b)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])}</a></td>
                  </tr>
                </tbody>
              </table>
            </section>

            {b2b_banner(lang, cfg)}
            """

            write_html(
                f"{lang}/compare/{comp['pair']}/index.html",
                render_layout(
                    lang=lang,
                    rel_route=f"compare/{comp['pair']}/",
                    title=comp_title,
                    description=comp["verdict"][lang],
                    body_html=comp_body,
                    cfg=cfg,
                ),
            )
            sitemap_urls.append(f"{base_url}/{lang}/compare/{comp['pair']}/")

        # 5. B2B Services + Interactive ROI Calculator + Simulated AI Chat Demo page
        wa_base = "https://wa.me/85247565533?text="
        is_zh = lang == "zh"
        svc_title = (
            "香港／台灣中小企 B2B AI 自動化代工方案與互動 Demo"
            if is_zh
            else "Done-For-You B2B AI Automation Packages & Live Demo"
        )
        svc_desc = (
            "固定報價、7–14 天快速交付：24 小時 WhatsApp/IG AI 客服預約機械人、社群短片內容自動化 SOP、報價單與內部知識庫自動化。"
            if is_zh
            else "Fixed-price, 7–14 day delivery: 24/7 WhatsApp/IG AI lead & booking bots, automated content pipelines, and internal CRM/invoice workflows."
        )
        svc_body = f"""
        <section class="hero">
          <span class="badge badge-green">{'固定報價 · 7–14 天快速交付' if is_zh else 'Fixed-Scope · 7–14 Day Delivery'}</span>
          <h1>{html.escape(svc_title)}</h1>
          <p class="lead">{html.escape(svc_desc)}</p>
        </section>

        <section id="b2b-chat-demo" data-lang="{lang}" class="card">
          <h2 style="margin-top:0;">{'互動實機示範：24/7 AI 自動覆客與 CRM 登記' if is_zh else 'Interactive Live Demo: 24/7 AI Auto-Reply & CRM Capture'}</h2>
          <p class="muted" style="margin-top:0;">{'點擊下方常見客戶情境或自行輸入問題，立即體驗 AI 如何在 1 秒內精準回覆並自動寫入 CRM：' if is_zh else 'Click a common customer scenario below or type your own question to see how an AI agent replies in <1s and logs leads automatically:'}</p>
          <div class="preset-row">
            <button type="button" class="pill-btn" data-preset="clinic">{'🏥 醫美／診所週末預約查詢' if is_zh else '🏥 Clinic Booking Inquiry'}</button>
            <button type="button" class="pill-btn" data-preset="ecom">{'📦 網店運費與出貨查詢' if is_zh else '📦 E-commerce Shipping Query'}</button>
            <button type="button" class="pill-btn" data-preset="course">{'🎓 課程新手報讀諮詢' if is_zh else '🎓 Course / Training Inquiry'}</button>
          </div>
          <div id="chat-messages" class="chat-box">
            <div class="chat-msg chat-ai">{'您好！我是 AIStackCalc 企業 AI 客服示範助理。請點擊上方情境按鈕，或直接輸入任何客戶常見問題測試回覆效果！' if is_zh else 'Hi! I am the AIStackCalc B2B AI Assistant Demo. Click any preset above or type a customer question below to test instant replies!'}</div>
          </div>
          <div class="chat-input-row">
            <input id="chat-user-input" type="text" placeholder="{'輸入客戶查詢測試（例如：請問報價多少？）' if is_zh else 'Type a sample customer question...'}" />
            <button id="chat-send-btn" type="button" class="btn">{'發送測試' if is_zh else 'Send'}</button>
          </div>
        </section>

        <section id="b2b-roi-calc" data-lang="{lang}" class="card">
          <h2 style="margin-top:0;">{'企業導入 AI 自動化回本計算機（ROI）' if is_zh else 'B2B AI Automation ROI & Payback Calculator'}</h2>
          <div class="calc-grid">
            <div class="slider-group">
              <div class="slider-header">
                <label for="roi-hours">{'每人每日重複工序時數' if is_zh else 'Daily Repetitive Hours / Staff'}</label>
                <span id="roi-val-hours" class="slider-val">2h</span>
              </div>
              <input id="roi-hours" type="range" min="1" max="8" step="0.5" value="2" />
            </div>
            <div class="slider-group">
              <div class="slider-header">
                <label for="roi-people">{'相關團隊人數' if is_zh else 'Team Members Affected'}</label>
                <span id="roi-val-people" class="slider-val">2</span>
              </div>
              <input id="roi-people" type="range" min="1" max="15" step="1" value="2" />
            </div>
            <div class="slider-group">
              <div class="slider-header">
                <label for="roi-rate">{'平均時薪估算' if is_zh else 'Avg. Hourly Cost'}</label>
                <span id="roi-val-rate" class="slider-val">$15</span>
              </div>
              <input id="roi-rate" type="range" min="10" max="50" step="1" value="15" />
            </div>
          </div>
          <div class="summary-strip">
            <div class="stat-box">
              <div class="stat-label">{'每月可節省工時（80% 自動化）' if is_zh else 'Monthly Hours Saved (80% Automated)'}</div>
              <div id="roi-hours-saved" class="stat-num">0h</div>
            </div>
            <div class="stat-box highlight">
              <div class="stat-label">{'每月等值人手成本節省' if is_zh else 'Est. Monthly Payroll Value Saved'}</div>
              <div id="roi-money-saved" class="stat-num" style="color:var(--accent-2);">$0</div>
            </div>
            <div class="stat-box">
              <div class="stat-label">{'對比入門方案預計回本週期' if is_zh else 'Est. Payback Period (Starter)'}</div>
              <div id="roi-payback" class="stat-num">—</div>
            </div>
          </div>
        </section>

        <section style="margin-top:28px;">
          <div class="b2b-banner" style="margin:0 0 24px;">
            <div>
              <span class="badge badge-green">{'本月限時 · 僅餘 2 個種子案例名額' if is_zh else 'Limited Offer · 2 Seed-Client Slots Left'}</span>
              <h2 style="margin:4px 0 8px;">{'種子合作夥伴 5 折體驗價：' if is_zh else 'Seed Partner 50% Off Launch Offer: '}<span data-usd="435">$435</span>{' 起' if is_zh else '+'}</h2>
              <p class="muted" style="margin:0; max-width:660px;">{'先付 50% 訂金開工，驗收滿意再付尾數；亦可選「低門檻月費方案」（設定費 ' if is_zh else '50% deposit to start, 50% upon delivery. Or choose our low-barrier monthly plan (setup '}<span data-usd="195">$195</span>{' + 月費 ' if is_zh else ' + '}<span data-usd="155">$155</span>{'/月包維護）。只需上線好用後提供兩句真實好評！' if is_zh else '/mo managed). Just share a short testimonial after launch!'}</p>
            </div>
            <a class="btn btn-green" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E6%9C%AC%E6%9C%88%E7%A8%AE%E5%AD%90%E5%AE%A2%E6%88%B65%E6%8A%98%E5%84%AA%E6%83%A0%E5%90%8D%E9%A1%8D" target="_blank" rel="noopener noreferrer">{'WhatsApp 預留 5 折名額 →' if is_zh else 'Claim 50% Off Slot →'}</a>
          </div>
          <h2>{'三大固定報價自動化套餐' if is_zh else '3 Fixed-Scope Automation Packages'}</h2>
          <div class="grid-3">
            <div class="card pkg-card">
              <div>
                <span class="badge badge-green">{'最受歡迎 · 7 天交付' if is_zh else 'Most Popular · 7 Days'}</span>
                <h3 style="margin:6px 0;">{'套餐 A：24/7 WhatsApp & IG AI 客服預約機械人' if is_zh else 'Package A: 24/7 WhatsApp & IG AI Lead Bot'}</h3>
                <div class="pkg-price" data-usd="870">$870</div>
                <p class="muted" style="font-size:0.86rem; margin-top:0;">{'一次性建置費（可選月費維護 ' if is_zh else 'One-time setup (optional maintenance '}<span data-usd="230">$230</span>{'/月）' if is_zh else '/mo)'}</p>
                <ul class="pros" style="padding-left:18px; font-size:0.9rem;">
                  <li>{'24 小時自然繁中／英文自動回覆常見查詢' if is_zh else '24/7 bilingual AI replies trained on your FAQ'}</li>
                  <li>{'自動收集姓名、電話與預約時段寫入 CRM' if is_zh else 'Auto-capture leads & bookings to Sheets/Notion'}</li>
                  <li>{'複雜查詢自動標籤並通知真人接手' if is_zh else 'Smart escalation to human staff when needed'}</li>
                </ul>
              </div>
              <a class="btn btn-green" style="text-align:center;" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90A%EF%BC%9A24%E5%B0%8F%E6%99%82AI%E5%AE%A2%E6%9C%8D%E9%A0%90%E7%B4%84%E6%A9%9F%E6%A2%B0%E4%BA%BA" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 A →' if is_zh else 'Inquire Package A →'}</a>
            </div>

            <div class="card pkg-card">
              <div>
                <span class="badge">{'個人 IP 與行銷團隊 · 10 天交付' if is_zh else 'Marketing Teams · 10 Days'}</span>
                <h3 style="margin:6px 0;">{'套餐 B：社群與短影音 AI 自動化內容流水線' if is_zh else 'Package B: Automated Content & Shorts SOP'}</h3>
                <div class="pkg-price" data-usd="1130">$1,130</div>
                <p class="muted" style="font-size:0.86rem; margin-top:0;">{'一次性建置費（可選月費優化 ' if is_zh else 'One-time setup (optional retainer '}<span data-usd="280">$280</span>{'/月）' if is_zh else '/mo)'}</p>
                <ul class="pros" style="padding-left:18px; font-size:0.9rem;">
                  <li>{'專屬品牌語氣 AI 選題＋短片腳本＋貼文生成器' if is_zh else 'Brand-tuned AI topic, script & caption pipeline'}</li>
                  <li>{'自動寫入 Notion 內容排程日曆' if is_zh else 'Auto-populated Notion content calendar'}</li>
                  <li>{'附完整團隊 SOP 文件與 60 分鐘線上培訓' if is_zh else 'Full team SOP documentation + 60-min training'}</li>
                </ul>
              </div>
              <a class="btn" style="text-align:center;" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90B%EF%BC%9A%E7%A4%BE%E7%BE%A4%E8%88%87%E7%9F%AD%E5%BD%B1%E9%9F%B3AI%E8%87%AA%E5%8B%95%E5%8C%96%E6%B5%81%E6%B0%B4%E7%B7%9A" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 B →' if is_zh else 'Inquire Package B →'}</a>
            </div>

            <div class="card pkg-card">
              <div>
                <span class="badge">{'中小企降本增效 · 14 天交付' if is_zh else 'SME Ops · 14 Days'}</span>
                <h3 style="margin:6px 0;">{'套餐 C：報價單／發票自動整理＋內部 AI 知識庫' if is_zh else 'Package C: Auto Invoice/CRM & Internal AI Hub'}</h3>
                <div class="pkg-price" data-usd="1540">$1,540</div>
                <p class="muted" style="font-size:0.86rem; margin-top:0;">{'一次性建置費（可選月費維護 ' if is_zh else 'One-time setup (optional maintenance '}<span data-usd="360">$360</span>{'/月）' if is_zh else '/mo)'}</p>
                <ul class="pros" style="padding-left:18px; font-size:0.9rem;">
                  <li>{'自動讀取 PDF 報價單／發票寫入 Excel／Notion' if is_zh else 'Auto-parse PDF quotes/invoices into Sheets/CRM'}</li>
                  <li>{'企業內部 AI SOP 問答助手（加速新人培訓）' if is_zh else 'Internal AI SOP assistant for fast onboarding'}</li>
                  <li>{'可部署於自有伺服器／NAS 確保商業資料私隱' if is_zh else 'Self-hosted/NAS deployment option for full privacy'}</li>
                </ul>
              </div>
              <a class="btn btn-outline" style="text-align:center;" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90C%EF%BC%9A%E5%A0%B1%E5%83%B9%E5%96%AE%E8%87%AA%E5%8B%95%E6%95%B4%E7%90%86%E8%88%87AI%E7%9F%A5%E8%AD%98%E5%BA%AB" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 C →' if is_zh else 'Inquire Package C →'}</a>
            </div>
          </div>
        </section>
        """

        write_html(
            f"{lang}/services/index.html",
            render_layout(
                lang=lang,
                rel_route="services/",
                title=svc_title,
                description=svc_desc,
                body_html=svc_body,
                cfg=cfg,
            ),
        )
        sitemap_urls.append(f"{base_url}/{lang}/services/")

    # robots.txt & sitemap.xml
    (DIST_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base_url}/sitemap.xml\n",
        encoding="utf-8",
    )
    today = date.today().isoformat()
    url_entries = "\n".join(
        f"  <url><loc>{html.escape(u)}</loc><lastmod>{today}</lastmod></url>"
        for u in sitemap_urls
    )
    (DIST_DIR / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{url_entries}\n"
        f"</urlset>\n",
        encoding="utf-8",
    )

    total_html = len(list(DIST_DIR.rglob("*.html")))
    print(f"Build complete: generated {total_html} HTML pages + sitemap.xml ({len(sitemap_urls)} URLs) in {DIST_DIR}")
    return total_html


if __name__ == "__main__":
    build()
