(function () {
  const CURRENCIES = {
    USD: { symbol: "$", rate: 1.0 },
    HKD: { symbol: "HK$", rate: 7.8 },
    TWD: { symbol: "NT$", rate: 32.5 }
  };

  function getCurrency() {
    const saved = localStorage.getItem("aistack_currency");
    return CURRENCIES[saved] ? saved : "USD";
  }

  function formatPrice(usdAmount, code) {
    const c = CURRENCIES[code] || CURRENCIES.USD;
    const val = usdAmount * c.rate;
    const digits = val >= 100 ? 0 : 2;
    return `${c.symbol}${val.toLocaleString(undefined, {
      minimumFractionDigits: digits,
      maximumFractionDigits: digits
    })}`;
  }

  function updateStaticPrices(code) {
    document.querySelectorAll("[data-usd]").forEach((el) => {
      const usd = parseFloat(el.getAttribute("data-usd"));
      if (!Number.isNaN(usd)) {
        el.textContent = formatPrice(usd, code);
      }
    });
  }

  function calcToolMonthlyUsd(tool, llmMillions, autoTasks, mediaUnits) {
    if (tool.category === "llm") {
      if (tool.pricingModel === "flat") return tool.monthlyBaseUsd;
      return tool.monthlyBaseUsd + llmMillions * tool.unitPriceUsd;
    }
    if (tool.category === "automation") {
      if (tool.pricingModel === "flat") return tool.monthlyBaseUsd;
      const units = autoTasks / (tool.unitScale || 1000);
      return tool.monthlyBaseUsd + units * tool.unitPriceUsd;
    }
    if (tool.category === "media") {
      return tool.monthlyBaseUsd + mediaUnits * tool.unitPriceUsd;
    }
    return tool.monthlyBaseUsd;
  }

  function initCalculator() {
    const root = document.getElementById("ai-cost-calculator");
    if (!root || !window.__AISTACK_DATA__) return;

    const { tools, affiliates, lang } = window.__AISTACK_DATA__;
    const llmInput = document.getElementById("slider-llm");
    const autoInput = document.getElementById("slider-auto");
    const mediaInput = document.getElementById("slider-media");

    const llmLabel = document.getElementById("val-llm");
    const autoLabel = document.getElementById("val-auto");
    const mediaLabel = document.getElementById("val-media");

    const tbody = document.getElementById("calc-results-body");
    const elBaseline = document.getElementById("stat-baseline");
    const elOptimized = document.getElementById("stat-optimized");
    const elYearlySave = document.getElementById("stat-yearly-save");

    function render() {
      const code = getCurrency();
      const llmM = parseFloat(llmInput.value) || 0;
      const autoTasks = parseInt(autoInput.value, 10) || 0;
      const mediaUnits = parseInt(mediaInput.value, 10) || 0;

      llmLabel.textContent = `${llmM}M`;
      autoLabel.textContent = autoTasks.toLocaleString();
      mediaLabel.textContent = `${mediaUnits}`;

      const byCat = { llm: [], automation: [], media: [] };
      tools.forEach((t) => {
        if (!byCat[t.category]) return;
        const cost = calcToolMonthlyUsd(t, llmM, autoTasks, mediaUnits);
        byCat[t.category].push({ tool: t, cost });
      });

      Object.keys(byCat).forEach((cat) => {
        byCat[cat].sort((a, b) => a.cost - b.cost);
      });

      // Baseline = expensive typical stack (OpenAI + Zapier + HeyGen)
      const pickCost = (slug) => {
        const t = tools.find((x) => x.slug === slug);
        return t ? calcToolMonthlyUsd(t, llmM, autoTasks, mediaUnits) : 0;
      };
      const baselineMonthly =
        pickCost("openai") + pickCost("zapier") + pickCost("heygen");

      // Optimized = cheapest in each category (e.g., Gemini/DeepSeek + n8n-selfhosted/Make + CapCut/ElevenLabs)
      const optLlm = byCat.llm[0] ? byCat.llm[0].cost : 0;
      const optAuto = byCat.automation.find((x) => x.tool.slug !== "cloudflare" && x.tool.slug !== "notion-ai")?.cost || 0;
      const optMedia = byCat.media[0] ? byCat.media[0].cost : 0;
      const optimizedMonthly = optLlm + optAuto + optMedia;
      const yearlySave = Math.max(0, (baselineMonthly - optimizedMonthly) * 12);

      elBaseline.textContent = formatPrice(baselineMonthly, code);
      elOptimized.textContent = formatPrice(optimizedMonthly, code);
      elYearlySave.textContent = formatPrice(yearlySave, code);

      const featuredRows = [
        ...byCat.llm.slice(0, 4),
        ...byCat.automation.filter((x) => ["zapier", "make", "n8n", "n8n-selfhosted"].includes(x.tool.slug)),
        ...byCat.media.slice(0, 4)
      ];

      const visitText = lang === "zh" ? "前往官網 →" : "Visit →";
      const catNames = {
        llm: lang === "zh" ? "AI 模型 API" : "LLM API",
        automation: lang === "zh" ? "自動化流程" : "Automation",
        media: lang === "zh" ? "影音生成" : "AI Media"
      };

      tbody.innerHTML = featuredRows
        .map(({ tool, cost }) => {
          const aff = (affiliates[tool.slug] && affiliates[tool.slug].url) || "#";
          return `
            <tr>
              <td><a href="/${lang}/tools/${tool.slug}/"><strong>${tool.name}</strong></a></td>
              <td><span class="muted">${catNames[tool.category] || tool.category}</span></td>
              <td><strong>${formatPrice(cost, code)}</strong> / mo</td>
              <td><a class="btn btn-outline" href="${aff}" target="_blank" rel="noopener noreferrer sponsored">${visitText}</a></td>
            </tr>
          `;
        })
        .join("");
    }

    [llmInput, autoInput, mediaInput].forEach((el) => el.addEventListener("input", render));
    window.addEventListener("aistack:currency", render);
    render();
  }

  document.addEventListener("DOMContentLoaded", () => {
    const select = document.getElementById("currency-select");
    const current = getCurrency();
    if (select) {
      select.value = current;
      select.addEventListener("change", () => {
        localStorage.setItem("aistack_currency", select.value);
        updateStaticPrices(select.value);
        window.dispatchEvent(new CustomEvent("aistack:currency", { detail: select.value }));
      });
    }
    updateStaticPrices(current);
    initCalculator();
  });
})();
