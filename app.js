(() => {
  "use strict";

  let DATA = null;

  // Quiz state
  const quiz = {
    deck: [],
    current: null,
    score: 0,
    errors: 0,
    questions: 0,
  };

  // Ripassone state
  const ripassone = {
    sub: "guided",
    guidedSteps: [],
    guidedIndex: 0,
    selectedRule: "all",
    selectedCategory: "All",
    verbQuery: "",
  };

  // DOM helpers
  const $ = (id) => document.getElementById(id);

  function normalizeInput(text) {
    return text.trim().toLowerCase().split(/\s+/).join(" ");
  }

  function shuffle(array) {
    for (let i = array.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [array[i], array[j]] = [array[j], array[i]];
    }
    return array;
  }

  function getVerbTag(verb) {
    for (const [category, verbList] of Object.entries(DATA.categories)) {
      if (verbList.includes(verb)) return category;
    }
    return "Other";
  }

  function getVerbSummaryRow(verb) {
    const v = DATA.verbs[verb];
    const pcJe = v["passe compose"][0];
    const aux = pcJe.startsWith("je suis ") ? "etre" : "avoir";
    const pastPart = pcJe.split(" ").pop();
    const futJe = v["futur simple"][0];
    const futWord = futJe.includes(" ") ? futJe.split(" ").pop() : futJe.slice(2);
    const futStem = futWord.slice(0, -2) + "-";
    const presentSample = `${v.present[0]} / ${v.present[3]} / ${v.present[5]}`;
    return { verb, aux, pastPart, futStem, presentSample };
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // ---------------- QUIZ MODE ----------------

  function buildDeck() {
    const deck = [];
    for (const verb of Object.keys(DATA.verbs)) {
      for (const tense of DATA.tenses) {
        DATA.persons.forEach((person, idx) => {
          deck.push({
            verb,
            tense,
            person,
            answer: DATA.verbs[verb][tense][idx],
          });
        });
      }
    }
    return shuffle(deck);
  }

  function reinsertQuestion(deck, question) {
    if (deck.length === 0) {
      deck.push(question);
      return;
    }
    const windowSize = Math.min(10, deck.length);
    const offset = Math.floor(Math.random() * windowSize) + 1;
    const insertPos = Math.max(0, deck.length - offset);
    deck.splice(insertPos, 0, question);
  }

  function resetGame() {
    quiz.deck = buildDeck();
    quiz.score = 0;
    quiz.errors = 0;
    quiz.questions = 0;
    quiz.current = null;
    hideFeedback();
    nextQuestion();
  }

  function updateStats() {
    $("stat-score").textContent = quiz.score;
    $("stat-remaining").textContent = quiz.deck.length + (quiz.current ? 1 : 0);
    $("stat-errors").textContent = quiz.errors;
    $("stat-questions").textContent = quiz.questions;
  }

  function showFeedback(isOk, message) {
    const el = $("quiz-feedback");
    el.textContent = message;
    el.className = `feedback ${isOk ? "ok" : "err"}`;
  }

  function hideFeedback() {
    const el = $("quiz-feedback");
    el.className = "feedback hidden";
    el.textContent = "";
  }

  function nextQuestion() {
    if (quiz.deck.length === 0) {
      showFeedback(
        true,
        `Deck completed! Final score: ${quiz.score} (${quiz.errors} errors out of ${quiz.questions} questions). Deck reloaded!`
      );
      quiz.deck = buildDeck();
      quiz.score = 0;
      quiz.errors = 0;
      quiz.questions = 0;
    }

    quiz.current = quiz.deck.pop();
    $("prompt-tense").textContent = quiz.current.tense;
    $("prompt-tag").textContent = getVerbTag(quiz.current.verb);
    $("prompt-person").textContent = quiz.current.person;
    $("prompt-verb").textContent = quiz.current.verb;

    const input = $("quiz-input");
    input.value = "";
    updateStats();
    input.focus();
  }

  function handleQuizSubmit(e) {
    e.preventDefault();
    if (!quiz.current) return;

    const guess = normalizeInput($("quiz-input").value);
    if (!guess) return;

    quiz.questions += 1;
    if (guess === normalizeInput(quiz.current.answer)) {
      quiz.score += 1;
      showFeedback(true, `Correct! ${quiz.current.answer}`);
    } else {
      quiz.score -= 1;
      quiz.errors += 1;
      showFeedback(false, `Wrong! Correct answer: ${quiz.current.answer}`);
      reinsertQuestion(quiz.deck, quiz.current);
    }

    nextQuestion();
  }

  // ---------------- RIPASSONE MODE ----------------

  function buildGuidedSteps() {
    const steps = [];
    for (const tense of DATA.tenses) {
      steps.push({ type: "rule", tense, label: `Rule: ${tense}` });
    }
    steps.push({ type: "quick", label: "Quick Reference Table" });
    for (const [category, verbList] of Object.entries(DATA.categories)) {
      for (const verb of verbList) {
        steps.push({ type: "verb", verb, category, label: `Verb: ${verb}` });
      }
    }
    return steps;
  }

  function renderRuleCard(tense) {
    const rule = DATA.tense_rules[tense];
    return `
      <article class="card">
        <h2 class="rule-title">${escapeHtml(rule.title)}</h2>
        <p class="rule-usage"><strong>When to use:</strong> ${escapeHtml(rule.usage)}</p>
        <div class="rule-subtitle">How to form it</div>
        <pre class="rule-pre">${escapeHtml(rule.formation.join("\n"))}</pre>
        <div class="rule-subtitle">Key tips &amp; exceptions</div>
        <ul class="rule-list">
          ${rule.tips.map((t) => `<li>${escapeHtml(t)}</li>`).join("")}
        </ul>
      </article>
    `;
  }

  function renderVerbCard(verb) {
    const verbData = DATA.verbs[verb];
    const tag = getVerbTag(verb);
    const boxes = DATA.tenses
      .map(
        (tense) => `
        <div class="tense-box">
          <h3>${escapeHtml(tense)}</h3>
          <ul>
            ${verbData[tense].map((form) => `<li>${escapeHtml(form)}</li>`).join("")}
          </ul>
        </div>
      `
      )
      .join("");

    return `
      <article class="card">
        <div class="verb-header">
          <h2>${escapeHtml(verb)}</h2>
          <span class="pill pill-accent">${escapeHtml(tag)}</span>
        </div>
        <div class="tense-grid">${boxes}</div>
      </article>
    `;
  }

  function renderQuickReferenceCard() {
    const rows = Object.keys(DATA.verbs)
      .map((verb) => {
        const r = getVerbSummaryRow(verb);
        return `
          <tr>
            <td><button class="link-btn" data-jump-verb="${escapeHtml(r.verb)}">${escapeHtml(r.verb)}</button></td>
            <td>${escapeHtml(r.aux)}</td>
            <td>${escapeHtml(r.pastPart)}</td>
            <td><code>${escapeHtml(r.futStem)}</code></td>
            <td>${escapeHtml(r.presentSample)}</td>
          </tr>
        `;
      })
      .join("");

    return `
      <article class="card">
        <h2 class="rule-title">All ${Object.keys(DATA.verbs).length} Verbs at a Glance</h2>
        <p class="rule-usage">Tap any verb to open its full conjugation table.</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Verb</th>
                <th>Aux</th>
                <th>Past Part.</th>
                <th>Futur/Cond</th>
                <th>Present (je / nous / ils)</th>
              </tr>
            </thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
      </article>
    `;
  }

  function renderRipassone() {
    const container = $("ripassone-body");

    if (ripassone.sub === "guided") {
      const steps = ripassone.guidedSteps;
      const step = steps[ripassone.guidedIndex];
      let contentHtml = "";
      if (step.type === "rule") contentHtml = renderRuleCard(step.tense);
      else if (step.type === "quick") contentHtml = renderQuickReferenceCard();
      else if (step.type === "verb") contentHtml = renderVerbCard(step.verb);

      container.innerHTML = `
        <div class="guided-nav">
          <button id="guided-prev" class="btn btn-secondary" ${ripassone.guidedIndex === 0 ? "disabled" : ""}>Prev</button>
          <div class="guided-progress">
            Step ${ripassone.guidedIndex + 1} / ${steps.length}<br>
            <span>${escapeHtml(step.label)}</span>
          </div>
          <button id="guided-next" class="btn btn-primary" ${ripassone.guidedIndex === steps.length - 1 ? "disabled" : ""}>Next</button>
        </div>
        ${contentHtml}
      `;

      $("guided-prev").addEventListener("click", () => {
        if (ripassone.guidedIndex > 0) {
          ripassone.guidedIndex -= 1;
          renderRipassone();
        }
      });
      $("guided-next").addEventListener("click", () => {
        if (ripassone.guidedIndex < steps.length - 1) {
          ripassone.guidedIndex += 1;
          renderRipassone();
        }
      });
    } else if (ripassone.sub === "rules") {
      const chips = ["all", ...DATA.tenses]
        .map(
          (t) =>
            `<button class="chip ${ripassone.selectedRule === t ? "active" : ""}" data-rule="${escapeHtml(t)}">${escapeHtml(t === "all" ? "All tenses" : t)}</button>`
        )
        .join("");

      const tensesToShow = ripassone.selectedRule === "all" ? DATA.tenses : [ripassone.selectedRule];
      container.innerHTML = `
        <div class="filter-row">${chips}</div>
        ${tensesToShow.map(renderRuleCard).join("")}
      `;

      container.querySelectorAll("[data-rule]").forEach((btn) => {
        btn.addEventListener("click", () => {
          ripassone.selectedRule = btn.dataset.rule;
          renderRipassone();
        });
      });
    } else if (ripassone.sub === "quick") {
      container.innerHTML = renderQuickReferenceCard();
    } else if (ripassone.sub === "verbs") {
      const categories = ["All", ...Object.keys(DATA.categories)];
      const chips = categories
        .map(
          (c) =>
            `<button class="chip ${ripassone.selectedCategory === c ? "active" : ""}" data-cat="${escapeHtml(c)}">${escapeHtml(c)}</button>`
        )
        .join("");

      const query = normalizeInput(ripassone.verbQuery);
      const baseList =
        ripassone.selectedCategory === "All"
          ? Object.keys(DATA.verbs)
          : DATA.categories[ripassone.selectedCategory];
      const filtered = query ? baseList.filter((v) => v.includes(query)) : baseList;

      container.innerHTML = `
        <input
          id="verb-search"
          class="search-input"
          type="search"
          placeholder="Search verb (e.g. aller, prendre)..."
          value="${escapeHtml(ripassone.verbQuery)}"
          autocapitalize="off"
          autocorrect="off"
          spellcheck="false"
        >
        <div class="filter-row">${chips}</div>
        ${
          filtered.length
            ? filtered.map(renderVerbCard).join("")
            : '<div class="card status-card">No matching verbs found.</div>'
        }
      `;

      const searchEl = $("verb-search");
      searchEl.addEventListener("input", (e) => {
        ripassone.verbQuery = e.target.value;
        const pos = e.target.selectionStart;
        renderRipassone();
        const fresh = $("verb-search");
        fresh.focus();
        fresh.setSelectionRange(pos, pos);
      });

      container.querySelectorAll("[data-cat]").forEach((btn) => {
        btn.addEventListener("click", () => {
          ripassone.selectedCategory = btn.dataset.cat;
          renderRipassone();
        });
      });
    }

    // Wire up quick-reference verb jump buttons anywhere they appear
    container.querySelectorAll("[data-jump-verb]").forEach((btn) => {
      btn.addEventListener("click", () => {
        ripassone.sub = "verbs";
        ripassone.selectedCategory = "All";
        ripassone.verbQuery = btn.dataset.jumpVerb;
        syncRipassoneSubTabs();
        renderRipassone();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    });
  }

  function syncRipassoneSubTabs() {
    document.querySelectorAll(".sub-tab").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.sub === ripassone.sub);
    });
  }

  // ---------------- NAVIGATION & INIT ----------------

  function setMainTab(mode) {
    const isGame = mode === "game";
    $("tab-game").classList.toggle("active", isGame);
    $("tab-game").setAttribute("aria-selected", String(isGame));
    $("tab-ripassone").classList.toggle("active", !isGame);
    $("tab-ripassone").setAttribute("aria-selected", String(!isGame));

    $("view-game").classList.toggle("hidden", !isGame);
    $("view-ripassone").classList.toggle("hidden", isGame);

    if (isGame) {
      $("quiz-input").focus();
    } else {
      renderRipassone();
    }
  }

  async function init() {
    try {
      const response = await fetch("./verbs.json");
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      DATA = await response.json();
    } catch (err) {
      $("load-status").innerHTML =
        "Could not load <code>verbs.json</code>.<br>If opening locally, run <code>python3 -m http.server</code> in the repo folder and open <code>http://localhost:8000</code> (on GitHub Pages it works automatically).";
      return;
    }

    $("load-status").classList.add("hidden");
    ripassone.guidedSteps = buildGuidedSteps();

    $("tab-game").addEventListener("click", () => setMainTab("game"));
    $("tab-ripassone").addEventListener("click", () => setMainTab("ripassone"));
    $("quiz-form").addEventListener("submit", handleQuizSubmit);
    $("btn-reset-game").addEventListener("click", resetGame);

    document.querySelectorAll(".sub-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        ripassone.sub = btn.dataset.sub;
        syncRipassoneSubTabs();
        renderRipassone();
      });
    });

    resetGame();
    setMainTab("game");
  }

  init();
})();
