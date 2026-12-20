"""Pure Python calculator math shared by SSR, social scripts, and unit tests."""

CURRENCIES = {
    "USD": {"symbol": "$", "rate": 1.0},
    "HKD": {"symbol": "HK$", "rate": 7.8},
    "TWD": {"symbol": "NT$", "rate": 32.5},
}


def calc_tool_monthly_usd(tool: dict, llm_millions: float, auto_tasks: int, media_units: int) -> float:
    """Calculate estimated monthly USD cost for a tool given usage parameters."""
    category = tool.get("category", "")
    model = tool.get("pricingModel", "flat")
    base = float(tool.get("monthlyBaseUsd", 0.0))
    unit_price = float(tool.get("unitPriceUsd", 0.0))
    unit_scale = float(tool.get("unitScale", 1) or 1)

    if category == "llm":
        if model == "flat":
            return round(base, 2)
        return round(base + max(0.0, float(llm_millions)) * unit_price, 2)

    if category == "automation":
        if model == "flat":
            return round(base, 2)
        units = max(0, int(auto_tasks)) / unit_scale
        return round(base + units * unit_price, 2)

    if category == "media":
        return round(base + max(0, int(media_units)) * unit_price, 2)

    return round(base, 2)


def calc_stack_savings(tools: list[dict], llm_millions: float, auto_tasks: int, media_units: int) -> dict:
    """Compare typical expensive stack (OpenAI + Zapier + HeyGen) vs optimized stack."""
    by_slug = {t["slug"]: t for t in tools}

    def cost_of(slug: str) -> float:
        t = by_slug.get(slug)
        return calc_tool_monthly_usd(t, llm_millions, auto_tasks, media_units) if t else 0.0

    baseline = round(cost_of("openai") + cost_of("zapier") + cost_of("heygen"), 2)

    llm_costs = sorted(
        calc_tool_monthly_usd(t, llm_millions, auto_tasks, media_units)
        for t in tools if t["category"] == "llm"
    )
    auto_costs = sorted(
        calc_tool_monthly_usd(t, llm_millions, auto_tasks, media_units)
        for t in tools if t["category"] == "automation" and t["slug"] not in ("cloudflare", "notion-ai")
    )
    media_costs = sorted(
        calc_tool_monthly_usd(t, llm_millions, auto_tasks, media_units)
        for t in tools if t["category"] == "media"
    )

    optimized = round(
        (llm_costs[0] if llm_costs else 0.0)
        + (auto_costs[0] if auto_costs else 0.0)
        + (media_costs[0] if media_costs else 0.0),
        2,
    )
    monthly_savings = round(max(0.0, baseline - optimized), 2)
    yearly_savings = round(monthly_savings * 12, 2)

    return {
        "baseline_monthly_usd": baseline,
        "optimized_monthly_usd": optimized,
        "monthly_savings_usd": monthly_savings,
        "yearly_savings_usd": yearly_savings,
    }


def format_currency(usd_amount: float, currency_code: str = "USD") -> str:
    c = CURRENCIES.get(currency_code, CURRENCIES["USD"])
    val = usd_amount * c["rate"]
    if val >= 100:
        return f"{c['symbol']}{val:,.0f}"
    return f"{c['symbol']}{val:,.2f}"
