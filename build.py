"""Zero-dependency Python 3.11 Static Site Generator for AIStackCalc (ui-ux-pro-max html-tailwind)."""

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

ICONS = {
    "logo": '<svg class="w-6 h-6 text-blue-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="10" y2="10"/><line x1="14" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="10" y2="14"/><line x1="14" y1="14" x2="16" y2="14"/><line x1="8" y1="18" x2="16" y2="18"/></svg>',
    "sparkles": '<svg class="w-4 h-4 shrink-0" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3L12 3z"/></svg>',
    "arrow": '<svg class="w-4 h-4 shrink-0" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "check": '<svg class="w-4 h-4 shrink-0 text-emerald-600 mt-0.5" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    "alert": '<svg class="w-4 h-4 shrink-0 text-amber-600 mt-0.5" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>',
    "clinic": '<svg class="w-4 h-4 shrink-0 text-blue-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 6v12"/><path d="M6 12h12"/><rect x="3" y="3" width="18" height="18" rx="3"/></svg>',
    "package": '<svg class="w-4 h-4 shrink-0 text-blue-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16.5 9.4l-9-5.19"/><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>',
    "course": '<svg class="w-4 h-4 shrink-0 text-blue-600" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "globe": '<svg class="w-4 h-4 shrink-0" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
    "message": '<svg class="w-4 h-4 shrink-0" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
}

UI = {
    "en": {
        "lang_code": "en",
        "other_lang": "zh",
        "other_label": "繁體中文",
        "home": "Calculator",
        "tools": "Tools",
        "compare": "Comparisons",
        "services": "B2B Services",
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
        "col_action": "Action",
        "b2b_badge": "Done-For-You B2B Automation",
        "b2b_title": "Want to cut your company's AI & workflow costs by 50%+?",
        "b2b_desc": "We build fixed-price WhatsApp/IG AI lead bots, automated content pipelines, and n8n/Make workflows for HK & Taiwan SMEs.",
        "b2b_demo_btn": "View Packages & Live Demo",
        "b2b_btn": "Book Free 15-Min Audit",
        "featured_tools": "All 16 AI & Automation Tools",
        "popular_compares": "Popular Head-to-Head Comparisons",
        "pros": "Pros",
        "cons": "Cons",
        "free_tier": "Free Tier",
        "best_for": "Best For",
        "visit_official": "Try Official Site",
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
        "b2b_demo_btn": "查看方案與互動 Demo",
        "b2b_btn": "免費預約 15 分鐘評估",
        "featured_tools": "全部 16 個 AI 與自動化工具定價分析",
        "popular_compares": "熱門工具一對一深度對比",
        "pros": "優點",
        "cons": "缺點",
        "free_tier": "免費額度",
        "best_for": "最適合對象",
        "visit_official": "前往官網試用",
        "see_alts": "查看免費／更省錢替代方案",
        "verdict": "一句話結論",
        "key_diffs": "核心差異",
        "alts_title_tpl": "2026 最佳 {name} 免費與省錢替代方案",
        "alts_desc_tpl": "詳細比較比 {name} 更划算或免費的 AI 與自動化替代工具，附真實月費對比。",
        "disclosure": "聯盟行銷聲明：本站部分連結為合作夥伴推薦連結，經連結訂閱我們可能獲得分潤，絕不會增加您的任何費用。",
    },
}

TAILWIND_HEAD = """<script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            brand: { 50: '#EFF6FF', 100: '#DBEAFE', 600: '#2563EB', 700: '#1D4ED8' },
            cta: { 600: '#EA580C', 700: '#C2410C' }
          },
          fontFamily: {
            heading: ['Calistoga', 'Noto Sans TC', 'Georgia', 'serif'],
            sans: ['Inter', 'Noto Sans TC', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace']
          }
        }
      }
    }
  </script>"""


def load_json(name: str):
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def write_html(rel_path: str, content: str) -> None:
    target = DIST_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def b2b_banner(lang: str, cfg: dict) -> str:
    t = UI[lang]
    return f"""
    <section class="my-10 rounded-2xl bg-gradient-to-br from-blue-50 via-white to-orange-50/70 border border-blue-200/80 shadow-md p-6 md:p-8 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
      <div class="space-y-2 max-w-2xl">
        <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-blue-100 text-blue-800 border border-blue-200">
          {ICONS['sparkles']} {html.escape(t['b2b_badge'])}
        </span>
        <h2 class="font-heading text-2xl md:text-3xl text-slate-900 leading-snug">{html.escape(t['b2b_title'])}</h2>
        <p class="text-slate-600 text-sm md:text-base">{html.escape(t['b2b_desc'])}</p>
      </div>
      <div class="flex flex-wrap items-center gap-3 shrink-0">
        <a class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-sm text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 shadow-sm transition-all duration-150 cursor-pointer" href="/{lang}/services/">
          {html.escape(t['b2b_demo_btn'])} {ICONS['arrow']}
        </a>
        <a class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-sm text-white bg-orange-700 hover:bg-orange-600 shadow-sm hover:shadow-md transition-all duration-150 cursor-pointer" href="{html.escape(cfg['b2bBookingUrl'])}" target="_blank" rel="noopener noreferrer">
          {ICONS['message']} {html.escape(t['b2b_btn'])}
        </a>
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
  {TAILWIND_HEAD}
  <link rel="stylesheet" href="/assets/style.css" />
  {extra_head}
</head>
<body class="text-slate-800 antialiased selection:bg-blue-100 selection:text-blue-900">
  <header class="glass-nav sticky top-0 z-40 border-b border-slate-200/80">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-3 flex flex-wrap items-center justify-between gap-3">
      <a class="inline-flex items-center gap-2 text-lg font-extrabold tracking-tight text-slate-900 hover:text-blue-600 transition-colors cursor-pointer" href="/{lang}/">
        {ICONS['logo']}
        <span>AIStack<span class="text-blue-600">Calc</span></span>
      </a>
      <nav aria-label="Main navigation" class="flex flex-wrap items-center gap-2">
        <a class="inline-flex items-center min-h-[40px] px-3 py-1.5 rounded-lg text-sm font-medium text-slate-700 hover:text-blue-700 hover:bg-blue-50 transition-colors cursor-pointer" href="/{lang}/">{html.escape(t['home'])}</a>
        <a class="inline-flex items-center min-h-[40px] px-3 py-1.5 rounded-lg text-sm font-medium text-slate-700 hover:text-blue-700 hover:bg-blue-50 transition-colors cursor-pointer" href="/{lang}/#tools">{html.escape(t['tools'])}</a>
        <a class="inline-flex items-center min-h-[40px] px-3 py-1.5 rounded-lg text-sm font-medium text-slate-700 hover:text-blue-700 hover:bg-blue-50 transition-colors cursor-pointer" href="/{lang}/#comparisons">{html.escape(t['compare'])}</a>
        <a class="inline-flex items-center min-h-[40px] px-3.5 py-1.5 rounded-lg text-sm font-semibold text-blue-700 bg-blue-50 hover:bg-blue-100 border border-blue-200 transition-colors cursor-pointer" href="/{lang}/services/">{html.escape(t['services'])}</a>
        <select id="currency-select" aria-label="Currency" class="min-h-[40px] px-3 py-1.5 rounded-lg text-sm font-medium bg-white text-slate-800 border border-slate-300 hover:border-blue-400 cursor-pointer">
          <option value="USD">USD ($)</option>
          <option value="HKD">HKD (HK$)</option>
          <option value="TWD">TWD (NT$)</option>
        </select>
        <a class="inline-flex items-center gap-1.5 min-h-[40px] px-3 py-1.5 rounded-lg text-sm font-medium bg-white text-slate-700 hover:text-blue-700 border border-slate-300 hover:border-blue-400 transition-colors cursor-pointer" href="{html.escape(switch_href)}">
          {ICONS['globe']} {html.escape(t['other_label'])}
        </a>
      </nav>
    </div>
  </header>

  <main class="max-w-6xl mx-auto px-4 sm:px-6 pb-16">
    {body_html}
  </main>

  <footer class="border-t border-slate-200 bg-white/80 mt-12">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-8 space-y-2 text-sm text-slate-600">
      <p class="font-semibold text-slate-800">{html.escape(cfg['siteName'])} — {html.escape(cfg['tagline'][lang])}</p>
      <p>{html.escape(t['disclosure'])}</p>
      <p class="text-slate-500">© {date.today().year} {html.escape(cfg['siteName'])} · <a class="text-blue-600 hover:underline font-medium" href="/{lang}/services/">{html.escape(t['services'])}</a> · <a class="text-orange-700 hover:underline font-medium" href="{html.escape(cfg['b2bBookingUrl'])}" target="_blank" rel="noopener noreferrer">{html.escape(t['b2b_btn'])}</a></p>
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
  {TAILWIND_HEAD}
  <link rel="stylesheet" href="/assets/style.css" />
</head>
<body class="min-h-screen flex items-center justify-center px-4">
  <main class="glass-card max-w-md w-full rounded-2xl border border-slate-200 shadow-lg p-8 text-center space-y-6">
    <div class="inline-flex items-center justify-center gap-2 text-2xl font-extrabold text-slate-900">
      {ICONS['logo']} <span>AIStack<span class="text-blue-600">Calc</span></span>
    </div>
    <p class="text-slate-600">Choose your language / 請選擇語言</p>
    <div class="flex flex-col sm:flex-row gap-3 justify-center">
      <a class="inline-flex items-center justify-center min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-white bg-blue-600 hover:bg-blue-700 transition-colors cursor-pointer" href="/zh/">繁體中文（香港／台灣）</a>
      <a class="inline-flex items-center justify-center min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 transition-colors cursor-pointer" href="/en/">English (Global)</a>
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
                <article class="rounded-2xl bg-white border border-slate-200 p-6 shadow-sm hover:shadow-lg hover:border-blue-300 transition-all duration-200 flex flex-col justify-between space-y-4">
                  <div class="space-y-3">
                    <div class="flex items-start justify-between gap-2">
                      <h3 class="font-bold text-lg text-slate-900 leading-snug">
                        <a class="hover:text-blue-600 transition-colors" href="/{lang}/tools/{tool['slug']}/">{html.escape(tool['name'])}</a>
                      </h3>
                      <span class="shrink-0 inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 border border-slate-200">{html.escape(tool['category'].upper())}</span>
                    </div>
                    <p class="text-sm text-slate-600 leading-relaxed">{html.escape(tool['summary'][lang])}</p>
                  </div>
                  <div class="flex flex-wrap gap-2 pt-2 border-t border-slate-100">
                    <a class="inline-flex items-center min-h-[36px] px-3 py-1 rounded-lg text-xs font-semibold text-blue-700 bg-blue-50 hover:bg-blue-100 transition-colors cursor-pointer" href="/{lang}/tools/{tool['slug']}/">{html.escape(t['tools'])}</a>
                    <a class="inline-flex items-center min-h-[36px] px-3 py-1 rounded-lg text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 transition-colors cursor-pointer" href="/{lang}/alternatives/{tool['slug']}/">{html.escape(t['see_alts'])}</a>
                  </div>
                </article>
                """
            )

        comp_links = "".join(
            f'<a class="inline-flex items-center min-h-[38px] px-3.5 py-1.5 rounded-full text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-700 hover:text-blue-700 border border-slate-200 hover:border-blue-300 transition-all duration-150 cursor-pointer" href="/{lang}/compare/{c["pair"]}/">{html.escape(tools_by_slug[c["toolA"]]["name"])} vs {html.escape(tools_by_slug[c["toolB"]]["name"])}</a>'
            for c in comparisons
        )

        embedded_data = json.dumps(
            {"tools": tools, "affiliates": affiliates, "lang": lang},
            ensure_ascii=False,
        )

        home_body = f"""
        <section class="pt-10 pb-8 md:pt-14 md:pb-10 space-y-5">
          <span class="inline-flex items-center gap-1.5 px-3.5 py-1 rounded-full text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200">
            {ICONS['sparkles']} {html.escape(t['hero_badge'])}
          </span>
          <h1 class="font-heading text-3xl sm:text-4xl md:text-5xl text-slate-900 tracking-tight leading-tight max-w-3xl">{html.escape(t['hero_title'])}</h1>
          <p class="text-slate-600 text-base md:text-lg max-w-2xl leading-relaxed">{html.escape(t['hero_desc'])}</p>
        </section>

        <section id="ai-cost-calculator" class="glass-card rounded-2xl border border-slate-200 shadow-lg p-6 md:p-8 space-y-6">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h2 class="font-heading text-xl md:text-2xl text-slate-900">{html.escape(t['calc_title'])}</h2>
            <span class="text-xs font-medium text-slate-500">{'拖動滑桿即時更新報價' if lang == 'zh' else 'Drag sliders for live pricing'}</span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="slider-llm" class="text-sm font-semibold text-slate-700">{html.escape(t['slider_llm'])}</label>
                <span id="val-llm" class="font-mono-num text-base font-bold text-blue-600">10M</span>
              </div>
              <input id="slider-llm" type="range" min="1" max="100" step="1" value="10" />
            </div>
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="slider-auto" class="text-sm font-semibold text-slate-700">{html.escape(t['slider_auto'])}</label>
                <span id="val-auto" class="font-mono-num text-base font-bold text-blue-600">10,000</span>
              </div>
              <input id="slider-auto" type="range" min="1000" max="100000" step="1000" value="10000" />
            </div>
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="slider-media" class="text-sm font-semibold text-slate-700">{html.escape(t['slider_media'])}</label>
                <span id="val-media" class="font-mono-num text-base font-bold text-blue-600">30</span>
              </div>
              <input id="slider-media" type="range" min="0" max="200" step="5" value="30" />
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5">
              <div class="text-xs font-medium text-slate-500">{html.escape(t['stat_baseline'])}</div>
              <div id="stat-baseline" class="font-mono-num text-2xl font-bold text-slate-800 mt-1">$0</div>
            </div>
            <div class="rounded-xl bg-blue-50/70 border border-blue-200 p-5">
              <div class="text-xs font-medium text-blue-700">{html.escape(t['stat_optimized'])}</div>
              <div id="stat-optimized" class="font-mono-num text-2xl font-bold text-blue-900 mt-1">$0</div>
            </div>
            <div class="rounded-xl bg-emerald-50 border border-emerald-300 p-5">
              <div class="text-xs font-semibold text-emerald-800">{html.escape(t['stat_save'])}</div>
              <div id="stat-yearly-save" class="font-mono-num text-2xl font-extrabold text-emerald-700 mt-1">$0</div>
            </div>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-200">
            <table class="w-full text-left border-collapse text-sm">
              <thead class="bg-slate-50 border-b border-slate-200 text-xs uppercase tracking-wider text-slate-500">
                <tr>
                  <th class="py-3 px-4 font-semibold">{html.escape(t['col_tool'])}</th>
                  <th class="py-3 px-4 font-semibold">{html.escape(t['col_cat'])}</th>
                  <th class="py-3 px-4 font-semibold">{html.escape(t['col_est'])}</th>
                  <th class="py-3 px-4 font-semibold text-right">{html.escape(t['col_action'])}</th>
                </tr>
              </thead>
              <tbody id="calc-results-body" class="bg-white divide-y divide-slate-100"></tbody>
            </table>
          </div>
        </section>

        {b2b_banner(lang, cfg)}

        <section id="tools" class="mt-12 space-y-5">
          <h2 class="font-heading text-2xl md:text-3xl text-slate-900">{html.escape(t['featured_tools'])}</h2>
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">{''.join(tool_cards)}</div>
        </section>

        <section id="comparisons" class="mt-12 rounded-2xl bg-white border border-slate-200 shadow-sm p-6 md:p-8 space-y-4">
          <h2 class="font-heading text-2xl text-slate-900">{html.escape(t['popular_compares'])}</h2>
          <div class="flex flex-wrap gap-2.5">{comp_links}</div>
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
            pros_li = "".join(
                f'<li class="flex items-start gap-2.5 text-slate-700">{ICONS["check"]}<span>{html.escape(p)}</span></li>'
                for p in tool["pros"][lang]
            )
            cons_li = "".join(
                f'<li class="flex items-start gap-2.5 text-slate-700">{ICONS["alert"]}<span>{html.escape(c)}</span></li>'
                for c in tool["cons"][lang]
            )
            alt_links = "".join(
                f'<a class="inline-flex items-center min-h-[38px] px-3.5 py-1.5 rounded-full text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-700 hover:text-blue-700 border border-slate-200 transition-colors cursor-pointer" href="/{lang}/tools/{a}/">{html.escape(tools_by_slug[a]["name"])}</a>'
                for a in tool["alternatives"]
                if a in tools_by_slug
            )
            related_comps = "".join(
                f'<a class="inline-flex items-center min-h-[38px] px-3.5 py-1.5 rounded-full text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-700 hover:text-blue-700 border border-slate-200 transition-colors cursor-pointer" href="/{lang}/compare/{c["pair"]}/">{html.escape(tools_by_slug[c["toolA"]]["name"])} vs {html.escape(tools_by_slug[c["toolB"]]["name"])}</a>'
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
            <section class="pt-10 pb-6 space-y-4">
              <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200">{html.escape(tool['category'].upper())}</span>
              <h1 class="font-heading text-3xl sm:text-4xl text-slate-900">{html.escape(tool['name'])} — {'Pricing & Review (2026)' if lang == 'en' else '2026 定價與實測分析'}</h1>
              <p class="text-slate-600 text-base md:text-lg max-w-2xl">{html.escape(tool['summary'][lang])}</p>
              <div class="flex flex-wrap gap-3 pt-2">
                <a class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-sm text-white bg-orange-700 hover:bg-orange-600 shadow-sm transition-all cursor-pointer" href="{html.escape(aff_url)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])} {ICONS['arrow']}</a>
                <a class="inline-flex items-center justify-center gap-2 min-h-[44px] px-5 py-2.5 rounded-xl font-semibold text-sm text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 shadow-sm transition-all cursor-pointer" href="/{lang}/alternatives/{tool['slug']}/">{html.escape(t['see_alts'])}</a>
              </div>
            </section>

            <section class="grid grid-cols-1 sm:grid-cols-3 gap-4 my-6">
              <div class="rounded-2xl bg-white border border-slate-200 p-5 shadow-sm">
                <div class="text-xs font-medium text-slate-500">{'Base Monthly Price' if lang == 'en' else '基本月費'}</div>
                <div class="font-mono-num text-2xl font-bold text-slate-900 mt-1" data-usd="{tool['monthlyBaseUsd']}">${tool['monthlyBaseUsd']}</div>
              </div>
              <div class="rounded-2xl bg-white border border-slate-200 p-5 shadow-sm">
                <div class="text-xs font-medium text-slate-500">{html.escape(tool['unitLabel'][lang])}</div>
                <div class="font-mono-num text-2xl font-bold text-blue-700 mt-1" data-usd="{tool['unitPriceUsd']}">${tool['unitPriceUsd']}</div>
              </div>
              <div class="rounded-2xl bg-white border border-slate-200 p-5 shadow-sm">
                <div class="text-xs font-medium text-slate-500">{html.escape(t['free_tier'])}</div>
                <div class="text-sm text-slate-700 mt-1.5 leading-relaxed">{html.escape(tool['freeTier'][lang])}</div>
              </div>
            </section>

            <section class="grid grid-cols-1 md:grid-cols-2 gap-5 my-6">
              <div class="rounded-2xl bg-white border border-slate-200 p-6 shadow-sm space-y-3">
                <h2 class="font-heading text-xl text-slate-900">{html.escape(t['pros'])}</h2>
                <ul class="space-y-2.5 text-sm">{pros_li}</ul>
              </div>
              <div class="rounded-2xl bg-white border border-slate-200 p-6 shadow-sm space-y-3">
                <h2 class="font-heading text-xl text-slate-900">{html.escape(t['cons'])}</h2>
                <ul class="space-y-2.5 text-sm">{cons_li}</ul>
              </div>
            </section>

            <section class="rounded-2xl bg-white border border-slate-200 p-6 shadow-sm space-y-4 my-6">
              <h2 class="font-heading text-xl text-slate-900">{html.escape(t['best_for'])}</h2>
              <p class="text-slate-600">{html.escape(tool['bestFor'][lang])}</p>
              <div class="pt-2 space-y-2">
                <h3 class="text-sm font-bold uppercase tracking-wider text-slate-500">{html.escape(t['see_alts'])}</h3>
                <div class="flex flex-wrap gap-2">{alt_links}</div>
              </div>
              {f'<div class="pt-2 space-y-2"><h3 class="text-sm font-bold uppercase tracking-wider text-slate-500">{html.escape(t["compare"])}</h3><div class="flex flex-wrap gap-2">{related_comps}</div></div>' if related_comps else ''}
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
                    <tr class="border-b border-slate-100 hover:bg-slate-50 transition-colors">
                      <td class="py-3.5 px-4"><a class="font-semibold text-slate-900 hover:text-blue-600" href="/{lang}/tools/{a['slug']}/">{html.escape(a['name'])}</a></td>
                      <td class="py-3.5 px-4 font-mono-num font-semibold text-slate-900" data-usd="{a['monthlyBaseUsd']}">${a['monthlyBaseUsd']}</td>
                      <td class="py-3.5 px-4 text-slate-600">{html.escape(a['freeTier'][lang])}</td>
                      <td class="py-3.5 px-4 text-right"><a class="inline-flex items-center justify-center min-h-[38px] px-3.5 py-1.5 rounded-lg text-sm font-semibold text-blue-700 bg-blue-50 hover:bg-blue-600 hover:text-white border border-blue-200 transition-colors cursor-pointer" href="{html.escape(aff_url)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])} &rarr;</a></td>
                    </tr>
                    """
                )

            alt_title = t["alts_title_tpl"].format(name=tool["name"])
            alt_desc = t["alts_desc_tpl"].format(name=tool["name"])

            alt_body = f"""
            <section class="pt-10 pb-6 space-y-4">
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-800 border border-emerald-200">{ICONS['sparkles']} {'2026 Cost-Saving Guide' if lang == 'en' else '2026 省錢替代指南'}</span>
              <h1 class="font-heading text-3xl sm:text-4xl text-slate-900">{html.escape(alt_title)}</h1>
              <p class="text-slate-600 text-base md:text-lg max-w-2xl">{html.escape(alt_desc)}</p>
            </section>

            <section class="rounded-2xl bg-white border border-slate-200 shadow-sm overflow-x-auto my-6">
              <table class="w-full text-left border-collapse text-sm">
                <thead class="bg-slate-50 border-b border-slate-200 text-xs uppercase tracking-wider text-slate-500">
                  <tr>
                    <th class="py-3 px-4 font-semibold">{html.escape(t['col_tool'])}</th>
                    <th class="py-3 px-4 font-semibold">{'Base / mo' if lang == 'en' else '基本月費'}</th>
                    <th class="py-3 px-4 font-semibold">{html.escape(t['free_tier'])}</th>
                    <th class="py-3 px-4 font-semibold text-right">{html.escape(t['col_action'])}</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">{''.join(rows)}</tbody>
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
            diffs_li = "".join(
                f'<li class="flex items-start gap-2.5 text-slate-700">{ICONS["check"]}<span>{html.escape(d)}</span></li>'
                for d in comp["keyDiffs"][lang]
            )

            comp_title = (
                f"{ta['name']} vs {tb['name']} (2026): Cost & Feature Comparison"
                if lang == "en"
                else f"{ta['name']} vs {tb['name']}（2026 實測對比：哪個更划算？）"
            )

            comp_body = f"""
            <section class="pt-10 pb-6 space-y-4">
              <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200">{html.escape(t['compare'])}</span>
              <h1 class="font-heading text-3xl sm:text-4xl text-slate-900">{html.escape(ta['name'])} vs {html.escape(tb['name'])}</h1>
              <p class="text-slate-600 text-base md:text-lg max-w-3xl leading-relaxed">{html.escape(comp['verdict'][lang])}</p>
            </section>

            <section class="rounded-2xl bg-white border border-slate-200 p-6 shadow-sm space-y-3 my-6">
              <h2 class="font-heading text-xl text-slate-900">{html.escape(t['key_diffs'])}</h2>
              <ul class="space-y-2.5 text-sm">{diffs_li}</ul>
            </section>

            <section class="rounded-2xl bg-white border border-slate-200 shadow-sm overflow-x-auto my-6">
              <table class="w-full text-left border-collapse text-sm">
                <thead class="bg-slate-50 border-b border-slate-200 text-xs uppercase tracking-wider text-slate-500">
                  <tr>
                    <th class="py-3.5 px-4 font-semibold">{'Metric' if lang == 'en' else '比較項目'}</th>
                    <th class="py-3.5 px-4 font-semibold text-slate-900">{html.escape(ta['name'])}</th>
                    <th class="py-3.5 px-4 font-semibold text-slate-900">{html.escape(tb['name'])}</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                  <tr>
                    <td class="py-3.5 px-4 font-medium text-slate-600">{'Base Monthly Cost' if lang == 'en' else '基本月費'}</td>
                    <td class="py-3.5 px-4 font-mono-num font-bold text-slate-900" data-usd="{ta['monthlyBaseUsd']}">${ta['monthlyBaseUsd']}</td>
                    <td class="py-3.5 px-4 font-mono-num font-bold text-slate-900" data-usd="{tb['monthlyBaseUsd']}">${tb['monthlyBaseUsd']}</td>
                  </tr>
                  <tr>
                    <td class="py-3.5 px-4 font-medium text-slate-600">{'Unit Rate' if lang == 'en' else '按量計費'}</td>
                    <td class="py-3.5 px-4"><span class="font-mono-num font-semibold text-blue-700" data-usd="{ta['unitPriceUsd']}">${ta['unitPriceUsd']}</span> <span class="text-slate-500">({html.escape(ta['unitLabel'][lang])})</span></td>
                    <td class="py-3.5 px-4"><span class="font-mono-num font-semibold text-blue-700" data-usd="{tb['unitPriceUsd']}">${tb['unitPriceUsd']}</span> <span class="text-slate-500">({html.escape(tb['unitLabel'][lang])})</span></td>
                  </tr>
                  <tr>
                    <td class="py-3.5 px-4 font-medium text-slate-600">{html.escape(t['free_tier'])}</td>
                    <td class="py-3.5 px-4 text-slate-700">{html.escape(ta['freeTier'][lang])}</td>
                    <td class="py-3.5 px-4 text-slate-700">{html.escape(tb['freeTier'][lang])}</td>
                  </tr>
                  <tr>
                    <td class="py-3.5 px-4 font-medium text-slate-600">{html.escape(t['best_for'])}</td>
                    <td class="py-3.5 px-4 text-slate-700">{html.escape(ta['bestFor'][lang])}</td>
                    <td class="py-3.5 px-4 text-slate-700">{html.escape(tb['bestFor'][lang])}</td>
                  </tr>
                  <tr>
                    <td class="py-3.5 px-4 font-medium text-slate-600">{html.escape(t['col_action'])}</td>
                    <td class="py-3.5 px-4"><a class="inline-flex items-center justify-center gap-1.5 min-h-[40px] px-4 py-2 rounded-xl font-semibold text-sm text-white bg-blue-600 hover:bg-blue-700 transition-colors cursor-pointer" href="{html.escape(aff_a)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])} {ICONS['arrow']}</a></td>
                    <td class="py-3.5 px-4"><a class="inline-flex items-center justify-center gap-1.5 min-h-[40px] px-4 py-2 rounded-xl font-semibold text-sm text-white bg-blue-600 hover:bg-blue-700 transition-colors cursor-pointer" href="{html.escape(aff_b)}" target="_blank" rel="noopener noreferrer sponsored">{html.escape(t['visit_official'])} {ICONS['arrow']}</a></td>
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
        <section class="pt-10 pb-6 space-y-4">
          <span class="inline-flex items-center gap-1.5 px-3.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-800 border border-emerald-200">{ICONS['sparkles']} {'固定報價 · 7–14 天快速交付' if is_zh else 'Fixed-Scope · 7–14 Day Delivery'}</span>
          <h1 class="font-heading text-3xl sm:text-4xl md:text-5xl text-slate-900 leading-tight max-w-3xl">{html.escape(svc_title)}</h1>
          <p class="text-slate-600 text-base md:text-lg max-w-2xl leading-relaxed">{html.escape(svc_desc)}</p>
        </section>

        <section id="b2b-chat-demo" data-lang="{lang}" class="glass-card rounded-2xl border border-slate-200 shadow-lg p-6 md:p-8 space-y-4 my-6">
          <div class="space-y-1">
            <h2 class="font-heading text-xl md:text-2xl text-slate-900">{'互動實機示範：24/7 AI 自動覆客與 CRM 登記' if is_zh else 'Interactive Live Demo: 24/7 AI Auto-Reply & CRM Capture'}</h2>
            <p class="text-sm text-slate-600">{'點擊下方常見客戶情境或自行輸入問題，立即體驗 AI 如何在 1 秒內精準回覆並自動寫入 CRM：' if is_zh else 'Click a common customer scenario below or type your own question to see how an AI agent replies in <1s and logs leads automatically:'}</p>
          </div>
          <div class="flex flex-wrap gap-2">
            <button type="button" class="inline-flex items-center gap-2 min-h-[40px] px-3.5 py-2 rounded-xl text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-800 border border-slate-200 hover:border-blue-300 transition-colors cursor-pointer" data-preset="clinic">{ICONS['clinic']} {'醫美／診所週末預約查詢' if is_zh else 'Clinic Booking Inquiry'}</button>
            <button type="button" class="inline-flex items-center gap-2 min-h-[40px] px-3.5 py-2 rounded-xl text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-800 border border-slate-200 hover:border-blue-300 transition-colors cursor-pointer" data-preset="ecom">{ICONS['package']} {'網店運費與出貨查詢' if is_zh else 'E-commerce Shipping Query'}</button>
            <button type="button" class="inline-flex items-center gap-2 min-h-[40px] px-3.5 py-2 rounded-xl text-sm font-medium bg-slate-50 hover:bg-blue-50 text-slate-800 border border-slate-200 hover:border-blue-300 transition-colors cursor-pointer" data-preset="course">{ICONS['course']} {'課程新手報讀諮詢' if is_zh else 'Course / Training Inquiry'}</button>
          </div>
          <div id="chat-messages" class="bg-slate-50 border border-slate-200 rounded-xl p-4 min-h-[220px] max-h-[360px] overflow-y-auto flex flex-col gap-3">
            <div class="self-start max-w-[85%] rounded-2xl rounded-bl-sm bg-white text-slate-800 border border-slate-200 px-4 py-3 text-sm leading-relaxed shadow-sm">{'您好！我是 AIStackCalc 企業 AI 客服示範助理。請點擊上方情境按鈕，或直接輸入任何客戶常見問題測試回覆效果！' if is_zh else 'Hi! I am the AIStackCalc B2B AI Assistant Demo. Click any preset above or type a customer question below to test instant replies!'}</div>
          </div>
          <div class="flex gap-2.5">
            <input id="chat-user-input" type="text" class="flex-1 min-h-[44px] px-4 py-2 rounded-xl bg-white border border-slate-300 text-slate-900 placeholder:text-slate-400 text-sm focus:border-blue-500" placeholder="{'輸入客戶查詢測試（例如：請問報價多少？）' if is_zh else 'Type a sample customer question...'}" />
            <button id="chat-send-btn" type="button" class="inline-flex items-center justify-center min-h-[44px] px-5 py-2 rounded-xl font-semibold text-sm text-white bg-blue-600 hover:bg-blue-700 transition-colors cursor-pointer">{'發送測試' if is_zh else 'Send'}</button>
          </div>
        </section>

        <section id="b2b-roi-calc" data-lang="{lang}" class="rounded-2xl bg-white border border-slate-200 shadow-sm p-6 md:p-8 space-y-6 my-8">
          <h2 class="font-heading text-xl md:text-2xl text-slate-900">{'企業導入 AI 自動化回本計算機（ROI）' if is_zh else 'B2B AI Automation ROI & Payback Calculator'}</h2>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="roi-hours" class="text-sm font-semibold text-slate-700">{'每人每日重複工序時數' if is_zh else 'Daily Repetitive Hours / Staff'}</label>
                <span id="roi-val-hours" class="font-mono-num text-base font-bold text-blue-600">2h</span>
              </div>
              <input id="roi-hours" type="range" min="1" max="8" step="0.5" value="2" />
            </div>
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="roi-people" class="text-sm font-semibold text-slate-700">{'相關團隊人數' if is_zh else 'Team Members Affected'}</label>
                <span id="roi-val-people" class="font-mono-num text-base font-bold text-blue-600">2</span>
              </div>
              <input id="roi-people" type="range" min="1" max="15" step="1" value="2" />
            </div>
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5 space-y-3">
              <div class="flex items-baseline justify-between gap-2">
                <label for="roi-rate" class="text-sm font-semibold text-slate-700">{'平均時薪估算' if is_zh else 'Avg. Hourly Cost'}</label>
                <span id="roi-val-rate" class="font-mono-num text-base font-bold text-blue-600">$15</span>
              </div>
              <input id="roi-rate" type="range" min="10" max="50" step="1" value="15" />
            </div>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div class="rounded-xl bg-slate-50 border border-slate-200 p-5">
              <div class="text-xs font-medium text-slate-500">{'每月可節省工時（80% 自動化）' if is_zh else 'Monthly Hours Saved (80% Automated)'}</div>
              <div id="roi-hours-saved" class="font-mono-num text-2xl font-bold text-slate-900 mt-1">0h</div>
            </div>
            <div class="rounded-xl bg-emerald-50 border border-emerald-300 p-5">
              <div class="text-xs font-semibold text-emerald-800">{'每月等值人手成本節省' if is_zh else 'Est. Monthly Payroll Value Saved'}</div>
              <div id="roi-money-saved" class="font-mono-num text-2xl font-extrabold text-emerald-700 mt-1">$0</div>
            </div>
            <div class="rounded-xl bg-blue-50/70 border border-blue-200 p-5">
              <div class="text-xs font-medium text-blue-700">{'對比入門方案預計回本週期' if is_zh else 'Est. Payback Period (Starter)'}</div>
              <div id="roi-payback" class="font-mono-num text-2xl font-bold text-blue-900 mt-1">—</div>
            </div>
          </div>
        </section>

        <section class="mt-10 space-y-6">
          <div class="rounded-2xl bg-gradient-to-r from-orange-50 via-white to-blue-50 border border-orange-200 shadow-md p-6 md:p-8 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
            <div class="space-y-2 max-w-2xl">
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-orange-100 text-orange-800 border border-orange-200">{ICONS['sparkles']} {'本月限時 · 僅餘 2 個種子案例名額' if is_zh else 'Limited Offer · 2 Seed-Client Slots Left'}</span>
              <h2 class="font-heading text-2xl md:text-3xl text-slate-900">{'種子合作夥伴 5 折體驗價：' if is_zh else 'Seed Partner 50% Off Launch Offer: '}<span class="font-mono-num text-orange-700" data-usd="435">$435</span>{' 起' if is_zh else '+'}</h2>
              <p class="text-slate-600 text-sm md:text-base">{'先付 50% 訂金開工，驗收滿意再付尾數；亦可選「低門檻月費方案」（設定費 ' if is_zh else '50% deposit to start, 50% upon delivery. Or choose our low-barrier monthly plan (setup '}<span class="font-mono-num font-semibold text-slate-800" data-usd="195">$195</span>{' + 月費 ' if is_zh else ' + '}<span class="font-mono-num font-semibold text-slate-800" data-usd="155">$155</span>{'/月包維護）。只需上線好用後提供兩句真實好評！' if is_zh else '/mo managed). Just share a short testimonial after launch!'}</p>
            </div>
            <a class="inline-flex items-center justify-center gap-2 min-h-[44px] px-6 py-3 rounded-xl font-semibold text-sm text-white bg-orange-700 hover:bg-orange-600 shadow-sm hover:shadow-md transition-all shrink-0 cursor-pointer" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E6%9C%AC%E6%9C%88%E7%A8%AE%E5%AD%90%E5%AE%A2%E6%88%B65%E6%8A%98%E5%84%AA%E6%83%A0%E5%90%8D%E9%A1%8D" target="_blank" rel="noopener noreferrer">{ICONS['message']} {'WhatsApp 預留 5 折名額' if is_zh else 'Claim 50% Off Slot'} {ICONS['arrow']}</a>
          </div>

          <h2 class="font-heading text-2xl md:text-3xl text-slate-900 pt-2">{'三大固定報價自動化套餐' if is_zh else '3 Fixed-Scope Automation Packages'}</h2>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <article class="rounded-2xl bg-white border-2 border-blue-600 shadow-lg p-6 flex flex-col justify-between space-y-6">
              <div class="space-y-4">
                <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-blue-50 text-blue-700 border border-blue-200">{'最受歡迎 · 7 天交付' if is_zh else 'Most Popular · 7 Days'}</span>
                <h3 class="font-bold text-xl text-slate-900">{'套餐 A：24/7 WhatsApp & IG AI 客服預約機械人' if is_zh else 'Package A: 24/7 WhatsApp & IG AI Lead Bot'}</h3>
                <div>
                  <div class="font-mono-num text-3xl font-extrabold text-slate-900" data-usd="870">$870</div>
                  <p class="text-xs text-slate-500 mt-1">{'一次性建置費（可選月費維護 ' if is_zh else 'One-time setup (optional maintenance '}<span class="font-mono-num font-semibold" data-usd="230">$230</span>{'/月）' if is_zh else '/mo)'}</p>
                </div>
                <ul class="space-y-2.5 text-sm text-slate-700">
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'24 小時自然繁中／英文自動回覆常見查詢' if is_zh else '24/7 bilingual AI replies trained on your FAQ'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'自動收集姓名、電話與預約時段寫入 CRM' if is_zh else 'Auto-capture leads & bookings to Sheets/Notion'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'複雜查詢自動標籤並通知真人接手' if is_zh else 'Smart escalation to human staff when needed'}</span></li>
                </ul>
              </div>
              <a class="inline-flex items-center justify-center gap-2 min-h-[44px] w-full px-4 py-2.5 rounded-xl font-semibold text-sm text-white bg-orange-700 hover:bg-orange-600 shadow-sm transition-colors cursor-pointer" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90A%EF%BC%9A24%E5%B0%8F%E6%99%82AI%E5%AE%A2%E6%9C%8D%E9%A0%90%E7%B4%84%E6%A9%9F%E6%A2%B0%E4%BA%BA" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 A' if is_zh else 'Inquire Package A'} {ICONS['arrow']}</a>
            </article>

            <article class="rounded-2xl bg-white border border-slate-200 shadow-sm hover:shadow-lg transition-shadow p-6 flex flex-col justify-between space-y-6">
              <div class="space-y-4">
                <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 border border-slate-200">{'個人 IP 與行銷團隊 · 10 天交付' if is_zh else 'Marketing Teams · 10 Days'}</span>
                <h3 class="font-bold text-xl text-slate-900">{'套餐 B：社群與短影音 AI 自動化內容流水線' if is_zh else 'Package B: Automated Content & Shorts SOP'}</h3>
                <div>
                  <div class="font-mono-num text-3xl font-extrabold text-slate-900" data-usd="1130">$1,130</div>
                  <p class="text-xs text-slate-500 mt-1">{'一次性建置費（可選月費優化 ' if is_zh else 'One-time setup (optional retainer '}<span class="font-mono-num font-semibold" data-usd="280">$280</span>{'/月）' if is_zh else '/mo)'}</p>
                </div>
                <ul class="space-y-2.5 text-sm text-slate-700">
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'專屬品牌語氣 AI 選題＋短片腳本＋貼文生成器' if is_zh else 'Brand-tuned AI topic, script & caption pipeline'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'自動寫入 Notion 內容排程日曆' if is_zh else 'Auto-populated Notion content calendar'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'附完整團隊 SOP 文件與 60 分鐘線上培訓' if is_zh else 'Full team SOP documentation + 60-min training'}</span></li>
                </ul>
              </div>
              <a class="inline-flex items-center justify-center gap-2 min-h-[44px] w-full px-4 py-2.5 rounded-xl font-semibold text-sm text-white bg-blue-600 hover:bg-blue-700 transition-colors cursor-pointer" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90B%EF%BC%9A%E7%A4%BE%E7%BE%A4%E8%88%87%E7%9F%AD%E5%BD%B1%E9%9F%B3AI%E8%87%AA%E5%8B%95%E5%8C%96%E6%B5%81%E6%B0%B4%E7%B7%9A" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 B' if is_zh else 'Inquire Package B'} {ICONS['arrow']}</a>
            </article>

            <article class="rounded-2xl bg-white border border-slate-200 shadow-sm hover:shadow-lg transition-shadow p-6 flex flex-col justify-between space-y-6">
              <div class="space-y-4">
                <span class="inline-flex items-center px-3 py-1 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 border border-slate-200">{'中小企降本增效 · 14 天交付' if is_zh else 'SME Ops · 14 Days'}</span>
                <h3 class="font-bold text-xl text-slate-900">{'套餐 C：報價單／發票自動整理＋內部 AI 知識庫' if is_zh else 'Package C: Auto Invoice/CRM & Internal AI Hub'}</h3>
                <div>
                  <div class="font-mono-num text-3xl font-extrabold text-slate-900" data-usd="1540">$1,540</div>
                  <p class="text-xs text-slate-500 mt-1">{'一次性建置費（可選月費維護 ' if is_zh else 'One-time setup (optional maintenance '}<span class="font-mono-num font-semibold" data-usd="360">$360</span>{'/月）' if is_zh else '/mo)'}</p>
                </div>
                <ul class="space-y-2.5 text-sm text-slate-700">
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'自動讀取 PDF 報價單／發票寫入 Excel／Notion' if is_zh else 'Auto-parse PDF quotes/invoices into Sheets/CRM'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'企業內部 AI SOP 問答助手（加速新人培訓）' if is_zh else 'Internal AI SOP assistant for fast onboarding'}</span></li>
                  <li class="flex items-start gap-2">{ICONS['check']}<span>{'可部署於自有伺服器／NAS 確保商業資料私隱' if is_zh else 'Self-hosted/NAS deployment option for full privacy'}</span></li>
                </ul>
              </div>
              <a class="inline-flex items-center justify-center gap-2 min-h-[44px] w-full px-4 py-2.5 rounded-xl font-semibold text-sm text-slate-800 bg-slate-100 hover:bg-slate-200 border border-slate-300 transition-colors cursor-pointer" href="{wa_base}%E6%83%B3%E6%9F%A5%E8%A9%A2%E5%A5%97%E9%A4%90C%EF%BC%9A%E5%A0%B1%E5%83%B9%E5%96%AE%E8%87%AA%E5%8B%95%E6%95%B4%E7%90%86%E8%88%87AI%E7%9F%A5%E8%AD%98%E5%BA%AB" target="_blank" rel="noopener noreferrer">{'WhatsApp 查詢套餐 C' if is_zh else 'Inquire Package C'} {ICONS['arrow']}</a>
            </article>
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
