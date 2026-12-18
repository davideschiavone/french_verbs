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
    selectedTenses: [],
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
    return text
      .replace(/[\u2018\u2019\u02bc`]/g, "'")
      .trim()
      .toLowerCase()
      .split(/\s+/)
      .join(" ");
  }

  function stripSubjonctifQue(normText) {
    if (normText.startsWith("que ")) return normText.slice(4);
    if (normText.startsWith("qu'")) return normText.slice(3);
    return normText;
  }

  function isCorrectAnswer(rawGuess, question) {
    const guess = normalizeInput(rawGuess);
    const expected = normalizeInput(question.answer);
    if (guess === expected) return true;
    if (question.tense === "subjonctif") {
      return guess === stripSubjonctifQue(expected);
    }
    return false;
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
    const subjSample = v.subjonctif ? `${v.subjonctif[0]} / ${v.subjonctif[3]}` : "";
    return { verb, aux, pastPart, futStem, presentSample, subjSample };
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // ---------------- QUIZ MODE ----------------

  function getActiveTenses() {
    return quiz.selectedTenses.length > 0 ? quiz.selectedTenses : DATA.tenses;
  }

  function renderTenseFilter() {
    const container = $("game-tense-chips");
    const summary = $("tense-filter-summary");
    const activeTenses = getActiveTenses();
    const isAll = activeTenses.length === DATA.tenses.length;

    summary.textContent = isAll
      ? `All ${DATA.tenses.length} active (tap to filter)`
      : `${activeTenses.length} / ${DATA.tenses.length} active (tap more to combine)`;

    const allChip = `<button type="button" class="chip ${isAll ? "active" : ""}" data-game-tense="all" aria-pressed="${isAll}">All</button>`;
    const tenseChips = DATA.tenses
      .map((tense) => {
        const isActive = !isAll && activeTenses.includes(tense);
        const prefix = isActive ? "&#10003; " : "";
        return `<button type="button" class="chip ${isActive ? "active" : ""}" data-game-tense="${escapeHtml(tense)}" aria-pressed="${isActive}">${prefix}${escapeHtml(tense)}</button>`;
      })
      .join("");

    container.innerHTML = allChip + tenseChips;

    container.querySelectorAll("[data-game-tense]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.dataset.gameTense;
        const currentlyAll = getActiveTenses().length === DATA.tenses.length;

        if (target === "all") {
          if (currentlyAll) return;
          quiz.selectedTenses = [...DATA.tenses];
        } else if (currentlyAll) {
          quiz.selectedTenses = [target];
        } else if (quiz.selectedTenses.includes(target)) {
          const remaining = quiz.selectedTenses.filter((t) => t !== target);
          quiz.selectedTenses = remaining.length > 0 ? remaining : [...DATA.tenses];
        } else {
          const nextSet = new Set([...quiz.selectedTenses, target]);
          quiz.selectedTenses = DATA.tenses.filter((t) => nextSet.has(t));
        }

        renderTenseFilter();
        resetGame();
      });
    });
  }

  function buildDeck() {
    const deck = [];
    const activeTenses = getActiveTenses();
    for (const verb of Object.keys(DATA.verbs)) {
      for (const tense of activeTenses) {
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

  function getSpecificVerbNote(question) {
    const { verb, tense } = question;
    const rule = DATA.tense_rules[tense];
    if (rule && rule.verb_notes && rule.verb_notes[verb]) {
      return rule.verb_notes[verb];
    }
    const v = DATA.verbs[verb];
    if (tense === "imparfait") {
      return `'${verb}' is regular here: from '${v.present[3]}' -> drop -ons, add imparfait ending.`;
    }
    if (tense === "passe compose") {
      const pp = v["passe compose"][2].split(" ").pop();
      return `'${verb}' uses regular avoir + past participle '${pp}'.`;
    }
    if (tense === "futur simple" || tense === "conditionnel") {
      const stem = getVerbSummaryRow(verb).futStem;
      return `'${verb}' uses regular stem '${stem}' + ${tense} ending.`;
    }
    if (tense === "subjonctif") {
      return `'${verb}' follows the regular rule from '${v.present[5]}' (boot) and '${v.present[3]}' (nous/vous).`;
    }
    if (tense === "present") {
      const group = verb.endsWith("ir") ? "-ir" : "-er";
      return `'${verb}' follows regular ${group} present endings.`;
    }
    return "";
  }

  function showOkFeedback(message) {
    const el = $("quiz-feedback");
    el.textContent = message;
    el.className = "feedback ok";
  }

  function showErrorFeedback(question, rawUserAnswer) {
    const el = $("quiz-feedback");
    const rule = DATA.tense_rules[question.tense];
    const recap = rule.recap || rule.formation.join(" ");
    const verbNote = getSpecificVerbNote(question);
    const cleanedInput = rawUserAnswer.trim();

    el.innerHTML = `
      <div class="feedback-head">
        <span>Wrong!</span>
        <span class="feedback-context">${escapeHtml(question.person)} + ${escapeHtml(question.verb)} (${escapeHtml(question.tense)})</span>
      </div>
      <div class="feedback-compare">
        <div class="feedback-row">
          <span class="feedback-label">You wrote</span>
          <code class="ans-chip ans-wrong">${escapeHtml(cleanedInput)}</code>
        </div>
        <div class="feedback-row">
          <span class="feedback-label">Correct</span>
          <code class="ans-chip ans-right">${escapeHtml(question.answer)}</code>
        </div>
      </div>
      <div class="feedback-recap">
        <div class="feedback-recap-title">Rule recap &mdash; ${escapeHtml(question.tense)}</div>
        <p class="feedback-recap-main">${escapeHtml(recap)}</p>
        ${verbNote ? `<p class="feedback-verb-note"><strong>${escapeHtml(question.verb)}:</strong> ${escapeHtml(verbNote)}</p>` : ""}
        <details class="feedback-details">
          <summary>Full ${escapeHtml(question.tense)} rule &amp; tips</summary>
          <div class="feedback-details-body">
            <pre class="rule-pre">${escapeHtml(rule.formation.join("\n"))}</pre>
            <ul class="rule-list">
              ${rule.tips.map((t) => `<li>${escapeHtml(t)}</li>`).join("")}
            </ul>
          </div>
        </details>
      </div>
    `;
    el.className = "feedback err";
  }

  function hideFeedback() {
    const el = $("quiz-feedback");
    el.className = "feedback hidden";
    el.textContent = "";
  }

  function nextQuestion() {
    quiz.current = quiz.deck.pop();
    const isSubj = quiz.current.tense === "subjonctif";
    $("prompt-tense").textContent = quiz.current.tense;
    $("prompt-tag").textContent = getVerbTag(quiz.current.verb);
    $("prompt-person").textContent = isSubj ? `(que) ${quiz.current.person}` : quiz.current.person;
    $("prompt-verb").textContent = quiz.current.verb;
    $("prompt-hint").innerHTML = isSubj
      ? "Type full form with pronoun &mdash; <code>que</code> / <code>qu'</code> is optional (e.g. <code>que je sois</code> or <code>je sois</code>)."
      : "Type the full form including pronoun (e.g. <code>je suis</code> or <code>j'ai</code>).";

    const input = $("quiz-input");
    input.value = "";
    updateStats();
    input.focus();
  }

  function handleQuizSubmit(e) {
    e.preventDefault();
    if (!quiz.current) return;

    const rawGuess = $("quiz-input").value;
    if (!normalizeInput(rawGuess)) return;

    const answered = quiz.current;
    quiz.questions += 1;
    if (isCorrectAnswer(rawGuess, answered)) {
      quiz.score += 1;
      if (quiz.deck.length === 0) {
        showOkFeedback(
          `Correct! ${answered.answer} — Deck completed! Final score: ${quiz.score} (${quiz.errors} errors out of ${quiz.questions} questions). Deck reloaded!`
        );
        quiz.deck = buildDeck();
        quiz.score = 0;
        quiz.errors = 0;
        quiz.questions = 0;
      } else {
        showOkFeedback(`Correct! ${answered.answer}`);
      }
    } else {
      quiz.score -= 1;
      quiz.errors += 1;
      showErrorFeedback(answered, rawGuess);
      reinsertQuestion(quiz.deck, answered);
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
            <td>${escapeHtml(r.subjSample)}</td>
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
                <th>Subjonctif (je / nous)</th>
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
    quiz.selectedTenses = [...DATA.tenses];
    ripassone.guidedSteps = buildGuidedSteps();
    renderTenseFilter();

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
