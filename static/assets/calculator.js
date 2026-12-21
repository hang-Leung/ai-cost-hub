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

      const pickCost = (slug) => {
        const t = tools.find((x) => x.slug === slug);
        return t ? calcToolMonthlyUsd(t, llmM, autoTasks, mediaUnits) : 0;
      };
      const baselineMonthly =
        pickCost("openai") + pickCost("zapier") + pickCost("heygen");

      const optLlm = byCat.llm[0] ? byCat.llm[0].cost : 0;
      const optAuto =
        byCat.automation.find((x) => x.tool.slug !== "cloudflare" && x.tool.slug !== "notion-ai")?.cost || 0;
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

      const visitText = lang === "zh" ? "前往官網" : "Visit";
      const catNames = {
        llm: lang === "zh" ? "AI 模型 API" : "LLM API",
        automation: lang === "zh" ? "自動化流程" : "Automation",
        media: lang === "zh" ? "影音生成" : "AI Media"
      };
      const catBadge = {
        llm: "bg-blue-50 text-blue-700 border-blue-200",
        automation: "bg-amber-50 text-amber-800 border-amber-200",
        media: "bg-emerald-50 text-emerald-700 border-emerald-200"
      };

      tbody.innerHTML = featuredRows
        .map(({ tool, cost }) => {
          const aff = (affiliates[tool.slug] && affiliates[tool.slug].url) || "#";
          return `
            <tr class="border-b border-slate-100 hover:bg-slate-50/90 transition-colors">
              <td class="py-3.5 px-4">
                <a href="/${lang}/tools/${tool.slug}/" class="font-semibold text-slate-900 hover:text-blue-600 transition-colors">${tool.name}</a>
              </td>
              <td class="py-3.5 px-4">
                <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border ${catBadge[tool.category] || "bg-slate-100 text-slate-700 border-slate-200"}">${catNames[tool.category] || tool.category}</span>
              </td>
              <td class="py-3.5 px-4 font-mono-num font-semibold text-slate-900">${formatPrice(cost, code)} <span class="text-xs font-sans font-normal text-slate-500">/ mo</span></td>
              <td class="py-3.5 px-4 text-right">
                <a class="inline-flex items-center justify-center gap-1 min-h-[38px] px-3.5 py-1.5 rounded-lg text-sm font-semibold text-blue-700 bg-blue-50 hover:bg-blue-600 hover:text-white border border-blue-200 transition-all duration-150 cursor-pointer" href="${aff}" target="_blank" rel="noopener noreferrer sponsored">${visitText} &rarr;</a>
              </td>
            </tr>
          `;
        })
        .join("");
    }

    [llmInput, autoInput, mediaInput].forEach((el) => el.addEventListener("input", render));
    window.addEventListener("aistack:currency", render);
    render();
  }

  function initB2BRoiCalculator() {
    const root = document.getElementById("b2b-roi-calc");
    if (!root) return;

    const hoursInput = document.getElementById("roi-hours");
    const peopleInput = document.getElementById("roi-people");
    const rateInput = document.getElementById("roi-rate");

    const valHours = document.getElementById("roi-val-hours");
    const valPeople = document.getElementById("roi-val-people");
    const valRate = document.getElementById("roi-val-rate");

    const outHours = document.getElementById("roi-hours-saved");
    const outMoney = document.getElementById("roi-money-saved");
    const outPayback = document.getElementById("roi-payback");
    const lang = root.getAttribute("data-lang") || "zh";

    function render() {
      const code = getCurrency();
      const hrs = parseFloat(hoursInput.value) || 2;
      const people = parseInt(peopleInput.value, 10) || 1;
      const rateUsd = parseFloat(rateInput.value) || 15;

      valHours.textContent = `${hrs}h`;
      valPeople.textContent = `${people}`;
      valRate.textContent = formatPrice(rateUsd, code);

      const monthlyHoursSaved = Math.round(hrs * people * 22 * 0.8);
      const monthlyUsdSaved = monthlyHoursSaved * rateUsd;
      const starterUsd = 870;
      const paybackWeeks =
        monthlyUsdSaved > 0 ? Math.max(1, Math.round((starterUsd / monthlyUsdSaved) * 4.3 * 10) / 10) : 0;

      outHours.textContent = `${monthlyHoursSaved}h / mo`;
      outMoney.textContent = formatPrice(monthlyUsdSaved, code);
      outPayback.textContent =
        lang === "zh" ? `約 ${paybackWeeks} 週回本` : `~${paybackWeeks} weeks`;
    }

    [hoursInput, peopleInput, rateInput].forEach((el) => el.addEventListener("input", render));
    window.addEventListener("aistack:currency", render);
    render();
  }

  function initAiChatDemo() {
    const root = document.getElementById("b2b-chat-demo");
    if (!root) return;

    const lang = root.getAttribute("data-lang") || "zh";
    const box = document.getElementById("chat-messages");
    const input = document.getElementById("chat-user-input");
    const sendBtn = document.getElementById("chat-send-btn");

    const presets = {
      clinic: {
        zh: {
          q: "請問你們週末有開嗎？想預約這週六下午做皮膚諮詢，收費大概多少？",
          a: "您好！我們週六營業時間為 10:00–19:00，目前本週六 14:30 與 16:00 仍有空檔。\n\n首次專業皮膚分析與療程諮詢為免費（約 30 分鐘），現場絕無硬性推銷。請問如何稱呼您？方便留下聯絡電話，我立即為您鎖定時段嗎？",
          meta: "AI 回覆耗時 0.8s · 自動寫入 Notion CRM · 標籤：高意向預約 / 週六下午"
        },
        en: {
          q: "Are you open this Saturday afternoon for a consultation? How much is the first visit?",
          a: "Hi! Yes, we're open Saturdays 10:00 AM–7:00 PM and currently have slots at 2:30 PM and 4:00 PM.\n\nYour initial 30-min consultation is complimentary with zero obligation. May I have your name and phone number so I can lock in a slot for you?",
          meta: "AI Reply 0.8s · Auto-logged to Notion CRM · Tag: High-Intent Booking"
        }
      },
      ecom: {
        zh: {
          q: "我昨晚下單了，請問寄去香港和台灣運費怎麼算？大概幾天會到？",
          a: "感謝您的訂購！寄送香港順豐免運門檻為 HK$300（未滿運費 HK$30，約 1–2 個工作天送達）；台灣滿 NT$1,200 免運（約 3–5 個工作天送達）。\n\n請提供您的訂單編號，我可立即為您查詢最新出貨進度！",
          meta: "AI 回覆耗時 0.7s · 自動查詢訂單狀態 · 24/7 零人工介入"
        },
        en: {
          q: "How much is shipping and how long does delivery take for my order?",
          a: "Thanks for your order! Standard delivery takes 2–4 business days and is free on orders over $40 (otherwise $5 flat rate).\n\nShare your order number here and I'll pull up your live tracking status right away!",
          meta: "AI Reply 0.7s · Order Lookup Triggered · Zero Human Workload"
        }
      },
      course: {
        zh: {
          q: "想了解你們的 AI 實戰課程適合完全沒有程式基礎的新手嗎？有線上回放嗎？",
          a: "非常適合！課程專為零程式基礎的上班族與企業主設計，全程採用無程式碼（No-Code）工具實作，並提供 180 天高清線上回放與專屬課後問答群。\n\n請問您目前最想解決哪類工作流程？我可以先發送課程大綱與早鳥優惠連結給您！",
          meta: "AI 回覆耗時 0.9s · 自動發送課程簡章 · 標籤：潛在學員"
        },
        en: {
          q: "Is your AI automation workshop beginner-friendly if I don't know how to code?",
          a: "100% beginner-friendly! Everything is taught step-by-step using no-code tools (Make & AI prompts), and you get 180-day replay access plus ready-to-import templates.\n\nWhat workflow are you hoping to automate first? I'll send you the syllabus right now!",
          meta: "AI Reply 0.9s · Syllabus Auto-Sent · Tag: Warm Course Lead"
        }
      }
    };

    function appendMsg(role, text, meta) {
      const div = document.createElement("div");
      div.className =
        role === "user"
          ? "self-end max-w-[85%] rounded-2xl rounded-br-sm bg-blue-600 text-white px-4 py-3 text-sm leading-relaxed shadow-sm whitespace-pre-line"
          : "self-start max-w-[85%] rounded-2xl rounded-bl-sm bg-white text-slate-800 border border-slate-200 px-4 py-3 text-sm leading-relaxed shadow-sm whitespace-pre-line";
      div.textContent = text;
      if (meta) {
        const m = document.createElement("div");
        m.className =
          "mt-2 pt-2 border-t border-slate-100 text-xs font-mono-num text-emerald-700 font-medium";
        m.textContent = meta;
        div.appendChild(m);
      }
      box.appendChild(div);
      box.scrollTop = box.scrollHeight;
    }

    function handleQuery(text, presetKey) {
      if (!text.trim()) return;
      appendMsg("user", text.trim());
      setTimeout(() => {
        if (presetKey && presets[presetKey]) {
          const p = presets[presetKey][lang] || presets[presetKey].zh;
          appendMsg("ai", p.a, p.meta);
        } else {
          const reply =
            lang === "zh"
              ? `已收到您的查詢：「${text.trim()}」。\n\n在實際企業部署中，AI 助理會立即檢索貴公司的價目表、FAQ 與預約行事曆，於 1 秒內精準回覆客戶並將潛在客戶資料自動寫入 Google Sheets / Notion CRM；遇到複雜問題則自動通知真人接手。`
              : `Got your message: "${text.trim()}".\n\nIn a live deployment, your AI agent checks your company's FAQ, pricing sheet, and calendar to reply in <1s, logs the lead to Notion/Sheets CRM, and escalates complex cases to your team automatically.`;
          const meta =
            lang === "zh"
              ? "AI 回覆耗時 0.9s · 已寫入 CRM · 支援 WhatsApp / IG / 網站同步"
              : "AI Reply 0.9s · Logged to CRM · Works on WhatsApp / IG / Web";
          appendMsg("ai", reply, meta);
        }
      }, 400);
    }

    root.querySelectorAll("[data-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.getAttribute("data-preset");
        const q = presets[key] && (presets[key][lang] || presets[key].zh).q;
        if (q) handleQuery(q, key);
      });
    });

    if (sendBtn && input) {
      sendBtn.addEventListener("click", () => {
        handleQuery(input.value, null);
        input.value = "";
      });
      input.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
          handleQuery(input.value, null);
          input.value = "";
        }
      });
    }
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
    initB2BRoiCalculator();
    initAiChatDemo();
  });
})();
