"""Weekly automated bilingual Faceless Shorts/Reels & Threads content generator (EN + Formal Traditional Chinese)."""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.calculator_math import calc_stack_savings, format_currency  # noqa: E402


def generate_batch() -> Path:
    cfg = json.loads((ROOT / "data" / "site-config.json").read_text(encoding="utf-8"))
    tools = json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
    comparisons = json.loads((ROOT / "data" / "comparisons.json").read_text(encoding="utf-8"))
    tools_by_slug = {t["slug"]: t for t in tools}

    today = date.today()
    week_num = today.isocalendar().week
    start_idx = (week_num * 5) % len(comparisons)
    selected = [comparisons[(start_idx + i) % len(comparisons)] for i in range(5)]

    savings_sample = calc_stack_savings(tools, llm_millions=20, auto_tasks=20000, media_units=40)
    save_usd = format_currency(savings_sample["yearly_savings_usd"], "USD")
    save_hkd = format_currency(savings_sample["yearly_savings_usd"], "HKD")
    base_url = cfg["baseUrl"].rstrip("/")

    lines = [
        f"# Weekly Bilingual Content Batch ({today.isoformat()})",
        "",
        f"> Auto-generated from `data/tools.json` & `data/comparisons.json`.",
        f"> Sample agency/solo stack yearly savings: **{save_usd} ({save_hkd}) / year**.",
        "",
        "---",
        "",
        "## Part 1: 5 Bilingual Faceless Shorts / IG Reels Scripts (30 sec each)",
        "",
    ]

    for idx, comp in enumerate(selected, start=1):
        ta = tools_by_slug[comp["toolA"]]
        tb = tools_by_slug[comp["toolB"]]
        url_zh = f"{base_url}/zh/compare/{comp['pair']}/"
        url_en = f"{base_url}/en/compare/{comp['pair']}/"

        lines.extend([
            f"### Short #{idx}: {ta['name']} vs {tb['name']}",
            "",
            "**[繁體中文書面語版 — @aistackcalc.hk IG Reels / YouTube Shorts]**",
            f"- **0–3s Hook（視覺大字）**：還在用 {ta['name']} 嗎？小心每個月都在多花冤枉錢！",
            f"- **3–12s 數據對比（錄屏計算機）**：基本月費 {ta['name']} US${ta['monthlyBaseUsd']} 對比 {tb['name']} US${tb['monthlyBaseUsd']}。{comp['keyDiffs']['zh'][0]}。",
            f"- **12–22s 一句話結論**：{comp['verdict']['zh']}",
            f"- **22–30s CTA**：我開發了一個 100% 免費的 AI 成本計算機，點擊主頁連結立即試算你每月可省多少！({url_zh})",
            "",
            "**[English Version — @aistackcalc YouTube Shorts / Reels]**",
            f"- **0–3s Hook**: Stop overpaying for {ta['name']} before checking this comparison.",
            f"- **3–12s Data Proof**: {comp['keyDiffs']['en'][0]}. Base monthly: ${ta['monthlyBaseUsd']} vs ${tb['monthlyBaseUsd']}.",
            f"- **12–22s Verdict**: {comp['verdict']['en']}",
            f"- **22–30s CTA**: Try our free AI Stack Cost Calculator in bio to see your exact yearly savings! ({url_en})",
            "",
        ])

    lines.extend([
        "---",
        "",
        "## Part 2: 5 Bilingual Threads / LinkedIn / X Posts",
        "",
    ])

    for idx, comp in enumerate(selected, start=1):
        ta = tools_by_slug[comp["toolA"]]
        tb = tools_by_slug[comp["toolB"]]
        lines.extend([
            f"### Post #{idx}: {ta['name']} vs {tb['name']}",
            f"- **ZH (@aistackcalc.hk)**：很多人常問 {ta['name']} 還是 {tb['name']} 更划算？一句話總結：{comp['verdict']['zh']} 我做了一個 100% 免費的雙語 AI 成本計算機，支援港幣／台幣／美金即時試算，連結放在留言區 👇",
            f"- **EN (@aistackcalc)**：{ta['name']} vs {tb['name']} in 10 seconds: {comp['verdict']['en']} Built a free client-side calculator to compare your exact monthly stack cost: {base_url}/en/compare/{comp['pair']}/",
            "",
        ])

    out_dir = ROOT / "content-queue"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"week-{today.isoformat()}.md"
    out_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated weekly social batch: {out_file}")
    return out_file


if __name__ == "__main__":
    generate_batch()
