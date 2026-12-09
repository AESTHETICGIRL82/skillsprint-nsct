(() => {
  "use strict";
  const KEY = "skillsprint-nsct-v1";
  const emptyState = () => ({ checks: {}, answers: {}, bookmarks: [], history: [], activityDays: [], partBDraft: "", partBDrafts: {} });
  let state = loadState();
  let catalog = null;
  let adsChoice = "unknown";
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const escapeHtml = value => String(value).replace(/[&<>"']/g, char => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char]));
  const shuffle = values => {
    const copy = [...values];
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  };
  function loadState() {
    try {
      const parsed = JSON.parse(localStorage.getItem(KEY) || "{}");
      const base = emptyState();
      return { ...base, ...parsed, checks: parsed.checks || {}, answers: parsed.answers || {}, bookmarks: parsed.bookmarks || [], history: parsed.history || [], activityDays: parsed.activityDays || [], partBDrafts: parsed.partBDrafts || {} };
    } catch (error) {
      console.warn("Could not read local study data.", error);
      return emptyState();
    }
  }
  function saveState() {
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
      return true;
    } catch (error) {
      console.error("Could not save local study data.", error);
      return false;
    }
  }
  function markActivity() {
    const today = new Date().toISOString().slice(0, 10);
    if (!state.activityDays.includes(today)) state.activityDays.push(today);
    state.activityDays = state.activityDays.slice(-366);
  }
  async function getCourseQuestions(slug) {
    const response = await fetch(`./assets/data/questions/${encodeURIComponent(slug)}.json`);
    if (!response.ok) throw new Error(`Could not load question set: ${slug}`);
    const data = await response.json();
    if (!Array.isArray(data) || data.length < 15 || data.some(item => !item.id || !Array.isArray(item.options) || item.options.length !== 4 || item.answer < 0 || item.answer > 3)) {
      throw new Error(`Question set is invalid or has fewer than 15 samples: ${slug}`);
    }
    return data;
  }
  async function getQuestions(slugs) {
    const sets = await Promise.all(slugs.map(getCourseQuestions));
    return sets.flat();
  }
  async function init() {
    try {
      const response = await fetch("./assets/data/courses.json");
      if (!response.ok) throw new Error("Course catalog could not be loaded.");
      catalog = await response.json();
    } catch (error) {
      console.error(error);
      const main = $("#main");
      if (main) main.insertAdjacentHTML("afterbegin", '<div class="notice warning" role="alert">Course data could not be loaded. Please reload while online.</div>');
      return;
    }
    initNavigation();
    initTheme();
    initConsent();
    initAds();
    initChecklist();
    initHome();
    initSyllabus();
    initPractice();
    initMock();
    initPartB();
    initProgress();
    initShare();
    if ("serviceWorker" in navigator && location.protocol !== "file:") {
      navigator.serviceWorker.register("./service-worker.js").catch(error => console.warn("Offline caching is unavailable.", error));
    }
  }
  function initNavigation() {
    const header = $(".site-header");
    const toggle = $(".menu-toggle");
    if (toggle && header) toggle.addEventListener("click", () => {
      const open = header.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }
  function initTheme() {
    const button = $(".theme-toggle");
    let theme = "light";
    try { theme = localStorage.getItem("skillsprint-theme") || "light"; } catch (_) {}
    document.documentElement.dataset.theme = theme;
    if (button) button.addEventListener("click", () => {
      theme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = theme;
      try { localStorage.setItem("skillsprint-theme", theme); } catch (error) { console.warn("Theme preference was not saved.", error); }
    });
  }
  function initConsent() {
    const preferences = $(".ad-preferences");
    const banner = $("#consent-banner");
    const essential = $("#consent-essential");
    const allow = $("#consent-ads");
    const open = $("#open-ad-choices");
    const status = $("#ad-choice-status");
    if ((!preferences && !banner) || !essential || !allow) return;
    try { adsChoice = localStorage.getItem("skillsprint-ads-consent") || "unknown"; } catch (error) {
      console.warn("Ad preference could not be read; optional ads stay disabled.", error);
    }
    if (!["allow", "essential"].includes(adsChoice)) adsChoice = "essential";
    if (status) status.textContent = adsChoice === "allow" ? "Current setting: ads allowed on this device." : "Current setting: essential only; ads are off.";
    const setChoice = choice => {
      adsChoice = choice;
      try {
        localStorage.setItem("skillsprint-ads-consent", choice);
      } catch (error) {
        console.warn("Ad preference could not be saved in this browser.", error);
      }
      if (banner) banner.hidden = true;
      if (status) status.textContent = choice === "allow" ? "Current setting: ads allowed on this device." : "Current setting: essential only; ads are off.";
      if (choice === "allow") loadConfiguredAds();
      else if (window.__skillsprintAdsLoaded) location.reload();
    };
    essential.addEventListener("click", () => setChoice("essential"));
    allow.addEventListener("click", () => setChoice("allow"));
    open?.addEventListener("click", () => {
      if (!banner || preferences) return;
      banner.hidden = !banner.hidden;
      if (!banner.hidden) essential.focus();
    });
  }
  function initAds() {
    if (adsChoice === "allow") loadConfiguredAds();
  }
  function loadConfiguredAds() {
    if (adsChoice !== "allow") return;
    const config = window.SKILLSPRINT_ADS;
    if (!config || config.enabled !== true || !/^ca-pub-\d+$/.test(config.publisherId || "")) return;
    const renderSlots = () => {
      const placements = $$("[data-ad-position]").filter(element =>
        element.dataset.adLoaded !== "true" && /^\d+$/.test(config.slots?.[element.dataset.adPosition] || "")
      );
      placements.forEach(element => {
        const ad = document.createElement("ins");
        ad.className = "adsbygoogle";
        ad.style.display = "block";
        ad.dataset.adClient = config.publisherId;
        ad.dataset.adSlot = config.slots[element.dataset.adPosition];
        ad.dataset.adFormat = "auto";
        ad.dataset.fullWidthResponsive = "true";
        element.replaceChildren(ad);
        element.dataset.adLoaded = "true";
        (window.adsbygoogle = window.adsbygoogle || []).push({});
      });
    };
    if (window.__skillsprintAdsScriptLoaded) {
      renderSlots();
      return;
    }
    if (window.__skillsprintAdsScriptLoading) return;
    const script = document.createElement("script");
    script.async = true;
    script.crossOrigin = "anonymous";
    script.src = `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${encodeURIComponent(config.publisherId)}`;
    script.onload = () => {
      window.__skillsprintAdsScriptLoading = false;
      window.__skillsprintAdsScriptLoaded = true;
      renderSlots();
    };
    script.onerror = () => {
      window.__skillsprintAdsScriptLoading = false;
      console.error("The configured ad script could not be loaded.");
      $$("[data-ad-position]").forEach(element => { element.textContent = "Ad unavailable. Please try again later."; });
    };
    window.__skillsprintAdsScriptLoading = true;
    window.__skillsprintAdsLoaded = true;
    document.head.appendChild(script);
  }
  function initChecklist() {
    $$("[data-topic-check]").forEach(input => {
      const key = input.dataset.topicCheck;
      input.checked = Boolean(state.checks[key]);
      input.addEventListener("change", () => {
        state.checks[key] = input.checked;
        markActivity();
        saveState();
      });
    });
  }
  function initHome() {
    const grid = $("#home-course-grid");
    const program = $("#home-program");
    const search = $("#home-search");
    if (grid && program && search) {
      const render = () => {
        const chosen = program.value;
        const term = search.value.trim().toLowerCase();
        const courses = catalog.courses.filter(course =>
          (!chosen || course.group === "Core" || course.programs.includes(chosen)) &&
          (!term || `${course.title} ${course.programs.join(" ")} ${course.topics.join(" ")}`.toLowerCase().includes(term))
        );
        grid.innerHTML = courses.length ? courses.map(courseCard).join("") : '<p class="empty-state">No matching courses.</p>';
      };
      program.addEventListener("change", render);
      search.addEventListener("input", render);
      render();
    }
    const questionCard = $("#home-question");
    if (questionCard) {
      const coreCourses = catalog.courses.filter(course => course.group === "Core");
      const chosenCourse = coreCourses[Math.floor(Math.random() * coreCourses.length)];
      getCourseQuestions(chosenCourse.slug).then(bank => {
        const question = bank[Math.floor(Math.random() * bank.length)];
        if (!question) throw new Error("The quick practice set is empty.");
        questionCard.innerHTML = `<span class="eyebrow">Quick practice · ${escapeHtml(question.course)}</span><h2>${escapeHtml(question.question)}</h2>${question.code ? `<pre><code>${escapeHtml(question.code)}</code></pre>` : ""}<ol class="option-list">${question.options.map((option, index) => `<li><button class="option-button" data-home-answer="${index}">${String.fromCharCode(65 + index)}. ${escapeHtml(option)}</button></li>`).join("")}</ol><p id="home-answer-feedback" class="answer-explanation" hidden></p><a class="text-link" href="./practice.html?course=${encodeURIComponent(chosenCourse.slug)}">More practice questions →</a>`;
        $$("[data-home-answer]", questionCard).forEach(button => button.addEventListener("click", () => {
          const selected = Number(button.dataset.homeAnswer);
          $$("[data-home-answer]", questionCard).forEach(option => {
            const index = Number(option.dataset.homeAnswer);
            option.disabled = true;
            if (index === question.answer) option.classList.add("correct");
            else if (index === selected) option.classList.add("incorrect");
          });
          const feedback = $("#home-answer-feedback", questionCard);
          feedback.textContent = `${selected === question.answer ? "Correct. " : `Not quite. The best answer is ${question.options[question.answer]}. `}${question.explanation}`;
          feedback.hidden = false;
        }));
      }).catch(error => {
        console.error(error);
        questionCard.innerHTML = '<p class="notice warning" role="alert">Sample question could not be loaded. <a href="./practice.html">Open practice questions</a>.</p>';
      });
    }
  }
  function courseCard(course) {
    return `<a class="course-card" href="./course-${encodeURIComponent(course.slug)}.html"><span class="eyebrow">${escapeHtml(course.group)}${course.programs.length ? ` · ${escapeHtml(course.programs.join(", "))}` : ""}</span><strong>${escapeHtml(course.title)}</strong><span>View topics and practice →</span></a>`;
  }
  function initSyllabus() {
    const search = $("#syllabus-search");
    const program = $("#syllabus-program");
    if (!search || !program) return;
    const sections = $$(".section-block");
    const coreGrid = $(".container > .course-grid");
    const filter = () => {
      const term = search.value.toLowerCase().trim();
      const chosen = program.value;
      const matches = course => !term || `${course.title} ${course.programs.join(" ")} ${course.topics.join(" ")}`.toLowerCase().includes(term);
      const coreMatches = catalog.courses.filter(course => course.group === "Core" && matches(course));
      if (coreGrid) coreGrid.innerHTML = coreMatches.length ? coreMatches.map(courseCard).join("") : '<p class="empty-state">No core courses match those filters.</p>';
      sections.forEach(section => {
        const grid = $(".course-grid", section);
        if (!grid) return;
        const sectionProgram = $("h2", section)?.textContent.split(" ")[0];
        const domainMatches = catalog.courses.filter(course => course.programs.includes(sectionProgram) && matches(course));
        grid.innerHTML = domainMatches.map(courseCard).join("");
        section.hidden = !domainMatches.length || Boolean(chosen && chosen !== sectionProgram);
      });
    };
    search.addEventListener("input", filter);
    program.addEventListener("change", filter);
  }
  function initPractice() {
    const start = $("#start-practice");
    const area = $("#practice-area");
    if (!start || !area) return;
    const courseSelect = $("#practice-course");
    catalog.courses.forEach(c => courseSelect.add(new Option(`${c.title}${c.group === "Domain" ? ` (${c.programs.join("/")})` : ""}`, c.slug)));
    const requested = new URLSearchParams(location.search).get("course");
    if (requested && catalog.courses.some(c => c.slug === requested)) courseSelect.value = requested;
    const competencySelect = $("#filter-competency");
    const competencies = [
      "code reading/debugging", "performance/capacity estimation", "software/system design",
      "data management/SQL", "secure engineering", "AI/ML practice", "networking/operations",
      "process/testing/tooling", "concurrency/synchronisation", "algorithms"
    ];
    competencies.forEach(value => competencySelect.add(new Option(value, value)));
    let questions = [];
    let index = 0;
    let timer = null;
    let remaining = 0;
    let mode = "instant";
    let sessionAnswers = {};
    const results = $("#practice-results");
    const filters = () => ({
      cognitive: $("#filter-cognitive").value,
      ga: $("#filter-ga").value,
      difficulty: $("#filter-difficulty").value,
      competency: competencySelect.value
    });
    const updateProgress = () => {
      const span = $("#practice-progress");
      if (span) span.style.width = `${questions.length ? Math.round(index / questions.length * 100) : 0}%`;
    };
    const record = (question, selected) => {
      const attempt = { correct: selected === question.answer, selected, at: new Date().toISOString(), course: question.course, topic: question.topic, GA: question.GA, competency: question.competency };
      sessionAnswers[question.id] = attempt;
      state.answers[question.id] = attempt;
      markActivity();
      saveState();
    };
    const finish = () => {
      if (timer) clearInterval(timer);
      timer = null;
      const done = questions.filter(q => sessionAnswers[q.id]);
      const right = done.filter(q => sessionAnswers[q.id].correct).length;
      const pct = done.length ? Math.round(right / done.length * 100) : 0;
      const topics = {};
      const categories = {};
      done.forEach(q => {
        const row = topics[q.topic] || (topics[q.topic] = { total: 0, correct: 0 });
        row.total++;
        if (sessionAnswers[q.id].correct) row.correct++;
        [`${q.GA}`, q.competency, q.cognitiveLevel].forEach(category => {
          const item = categories[category] || (categories[category] = { total: 0, correct: 0 });
          item.total++;
          if (sessionAnswers[q.id].correct) item.correct++;
        });
      });
      state.history.unshift({ type: mode, date: new Date().toISOString(), total: done.length, correct: right, percent: pct, topics, categories });
      state.history = state.history.slice(0, 50);
      saveState();
      results.hidden = false;
      results.innerHTML = `<h2>Session results</h2><p class="result-summary">${right} / ${done.length} correct · ${pct}%</p><p>Questions available in the pool: ${questions.length}. This Phase 2 sample selection does not represent a complete course bank.</p><h3>Topic insights</h3>${Object.entries(topics).map(([topic, row]) => `<p>${escapeHtml(topic)}: ${row.correct}/${row.total} correct</p>`).join("") || "<p>No answers recorded.</p>"}<h3>Category insights</h3>${Object.entries(categories).map(([name, row]) => `<p>${escapeHtml(name)}: ${row.correct}/${row.total} correct</p>`).join("")}<a class="button secondary" href="./progress.html">Open progress dashboard</a>`;
      area.innerHTML = '<div class="empty-state">Session complete. Your result is saved locally.</div>';
      updateProgress();
      $("#practice-clock").textContent = "";
    };
    const draw = () => {
      if (index >= questions.length) return finish();
      const q = questions[index];
      updateProgress();
      const prior = sessionAnswers[q.id];
      const answered = Boolean(prior);
      const bookmark = state.bookmarks.includes(q.id);
      area.innerHTML = `<article class="question-card"><div class="question-meta"><span class="pill">${escapeHtml(q.course)}</span><span class="pill">${escapeHtml(q.topic)}</span><span class="pill">${escapeHtml(q.cognitiveLevel)} · ${escapeHtml(q.GA)} · ${escapeHtml(q.difficulty)}</span></div><h2>Question ${index + 1} of ${questions.length}</h2><p>${escapeHtml(q.question)}</p>${q.code ? `<pre><code>${escapeHtml(q.code)}</code></pre>` : ""}<ol class="option-list">${q.options.map((option, i) => `<li><button class="option-button${answered && i === q.answer ? " correct" : ""}${answered && prior.selected === i && i !== q.answer ? " incorrect" : ""}" data-option="${i}" ${answered ? "disabled" : ""}>${String.fromCharCode(65 + i)}. ${escapeHtml(option)}</button></li>`).join("")}</ol><div class="question-actions"><button class="text-button" id="bookmark-question">${bookmark ? "★ Bookmarked" : "☆ Bookmark"}</button></div>${answered ? `<div class="answer-explanation"><strong>${prior.correct ? "Correct." : "Review this one."}</strong> ${escapeHtml(q.explanation)}</div>` : ""}<div class="question-actions">${answered ? '<button class="button" id="next-question">Next</button>' : mode === "timed" ? '<button class="button secondary" id="skip-question">Skip question</button>' : '<button class="text-button" id="show-hint">Show hint</button>'}</div><div id="hint" hidden class="answer-explanation">Focus on the course concept that most directly matches the task described.</div></article><div class="ad-slot between-questions" data-ad-position="content" aria-label="Optional advertisement"><span>Optional ad placement · disabled until configured and allowed</span></div>`;
      loadConfiguredAds();
      $$(".option-button", area).forEach(button => button.addEventListener("click", () => {
        const selected = Number(button.dataset.option);
        record(q, selected);
        if (mode === "instant") draw();
        else draw();
      }));
      $("#bookmark-question", area)?.addEventListener("click", () => {
        if (state.bookmarks.includes(q.id)) state.bookmarks = state.bookmarks.filter(id => id !== q.id);
        else state.bookmarks.push(q.id);
        saveState();
        draw();
      });
      $("#show-hint", area)?.addEventListener("click", () => { $("#hint", area).hidden = false; });
      $("#next-question", area)?.addEventListener("click", () => { index++; draw(); });
      $("#skip-question", area)?.addEventListener("click", () => { index++; draw(); });
    };
    start.addEventListener("click", async () => {
      if (timer) clearInterval(timer);
      results.hidden = true;
      area.innerHTML = '<div class="empty-state">Loading your selected sample sets…</div>';
      try {
        const slugs = courseSelect.value ? [courseSelect.value] : catalog.courses.map(c => c.slug);
        let pool = await getQuestions(slugs);
        const f = filters();
        pool = pool.filter(q => (!f.cognitive || q.cognitiveLevel === f.cognitive) && (!f.ga || q.GA === f.ga) && (!f.difficulty || q.difficulty === f.difficulty) && (!f.competency || q.competency === f.competency));
        mode = $("#practice-mode").value;
        sessionAnswers = {};
        if (mode === "review") pool = pool.filter(q => state.bookmarks.includes(q.id) || state.answers[q.id]?.correct === false);
        const availableCount = pool.length;
        if (mode === "timed") pool = shuffle(pool).slice(0, 20);
        else if (mode === "instant") pool = shuffle(pool).slice(0, 15);
        else pool = shuffle(pool);
        questions = pool;
        index = 0;
        if (!questions.length) {
          area.innerHTML = '<div class="empty-state">No questions match those filters yet. Try a broader selection or answer some questions first.</div>';
          return;
        }
        const poolNote = $("#practice-pool-note");
        if (poolNote) poolNote.textContent = `Showing ${questions.length} random question${questions.length === 1 ? "" : "s"} from ${availableCount} available; a different mix may appear next time.`;
        if (mode === "timed") {
          remaining = 40 * 60;
          const clock = $("#practice-clock");
          const tick = () => {
            clock.textContent = `${String(Math.floor(remaining / 60)).padStart(2, "0")}:${String(remaining % 60).padStart(2, "0")}`;
            if (remaining-- <= 0) finish();
          };
          tick();
          timer = setInterval(tick, 1000);
        }
        draw();
      } catch (error) {
        console.error(error);
        area.innerHTML = '<div class="notice warning" role="alert">Questions could not be loaded. Check your connection or reload the page.</div>';
      }
    });
    if (!requested) courseSelect.value = catalog.courses[0]?.slug || "";
    start.click();
  }
  function initMock() {
    const start = $("#start-mock");
    const area = $("#mock-area");
    if (!start || !area) return;
    const programSelect = $("#mock-program");
    let questions = [];
    let index = 0;
    let remaining = 7200;
    let timer = null;
    const answers = {};
    const flags = new Set();
    const results = $("#mock-results");
    const render = () => {
      const q = questions[index];
      if (!q) return;
      const chosen = answers[q.id];
      area.innerHTML = `<div class="content-card"><div class="question-meta"><span class="pill">${q.section}</span><span class="pill">${escapeHtml(q.course)}</span><span class="pill">${escapeHtml(q.GA)}</span></div><h2>Question ${index + 1} of ${questions.length}</h2><p>${escapeHtml(q.question)}</p><ol class="option-list">${q.options.map((option, i) => `<li><button class="option-button${chosen === i ? " selected" : ""}" data-mock-option="${i}">${String.fromCharCode(65 + i)}. ${escapeHtml(option)}</button></li>`).join("")}</ol><button id="flag-question" class="text-button">${flags.has(q.id) ? "★ Flagged" : "☆ Flag for review"}</button><button id="mock-submit" class="button secondary">Submit exam</button></div><div class="ad-slot between-questions" data-ad-position="content" aria-label="Optional advertisement"><span>Optional ad placement · disabled until configured and allowed</span></div><nav class="mock-nav" aria-label="Question navigation">${questions.map((item, i) => `<button aria-label="Go to question ${i + 1}" class="${answers[item.id] !== undefined ? "answered" : ""} ${flags.has(item.id) ? "flagged" : ""}" data-mock-nav="${i}">${i + 1}</button>`).join("")}</nav>`;
      loadConfiguredAds();
      $$(".option-button", area).forEach(button => button.addEventListener("click", () => { answers[q.id] = Number(button.dataset.mockOption); render(); }));
      $$(".mock-nav button", area).forEach(button => button.addEventListener("click", () => { index = Number(button.dataset.mockNav); render(); }));
      $("#flag-question", area).addEventListener("click", () => { flags.has(q.id) ? flags.delete(q.id) : flags.add(q.id); render(); });
      $("#mock-submit", area).addEventListener("click", () => submitMock(false));
    };
    const submitMock = automatic => {
      if (timer) clearInterval(timer);
      timer = null;
      const rows = questions.map(q => ({ q, correct: answers[q.id] === q.answer }));
      const correct = rows.filter(row => row.correct).length;
      const pct = rows.length ? Math.round(correct / rows.length * 100) : 0;
      const bands = pct >= 80 ? "Distinguished" : pct >= 65 ? "Proficient" : pct >= 50 ? "Competent" : "Not yet competent";
      const grouped = {};
      rows.forEach(({ q, correct: right }) => {
        const keys = [`Section: ${q.section}`, `Course: ${q.course}`, `GA: ${q.GA}`, `Competency: ${q.competency}`];
        keys.forEach(key => {
          const group = grouped[key] || (grouped[key] = { total: 0, right: 0 });
          group.total++;
          if (right) group.right++;
        });
        state.answers[q.id] = { correct: right, selected: answers[q.id] ?? null, at: new Date().toISOString(), course: q.course, topic: q.topic, GA: q.GA, competency: q.competency };
      });
      markActivity();
      state.history.unshift({ type: "full mock", date: new Date().toISOString(), total: rows.length, correct, percent: pct, groups: grouped });
      state.history = state.history.slice(0, 50);
      saveState();
      results.hidden = false;
      const groupRows = Object.entries(grouped).map(([name, data]) => `<tr><td>${escapeHtml(name)}</td><td>${data.right}/${data.total}</td></tr>`).join("");
      const share = `https://wa.me/?text=${encodeURIComponent(`I completed a SkillSprint NSCT practice mock: ${correct}/${rows.length} (${pct}%). Independent practice, not an official score.`)}`;
      results.innerHTML = `<h2>Mock results${automatic ? " · time expired" : ""}</h2><p class="result-summary">${correct}/${rows.length} correct · ${pct}% · ${bands}</p><p>Available preview pool: ${questions.length} unique questions. The supplied 60-question target and 45/15 split are used when the sample pool permits; no question was duplicated. This is not an official assessment.</p><table class="result-table"><thead><tr><th>Breakdown</th><th>Correct</th></tr></thead><tbody>${groupRows}</tbody></table><p><a class="button secondary" href="${share}" target="_blank" rel="noopener">Share result on WhatsApp</a> <a href="./progress.html">View progress</a></p>`;
      area.innerHTML = '<p class="empty-state">Mock submitted. Detailed answers are not shown here; review the related practice sets.</p>';
      $("#mock-clock").textContent = "";
    };
    start.addEventListener("click", async () => {
      if (!programSelect.value) {
        area.innerHTML = '<div class="notice warning">Select a programme to include its domain courses.</div>';
        return;
      }
      if (timer) clearInterval(timer);
      area.innerHTML = '<div class="empty-state">Preparing a randomized sample mock…</div>';
      results.hidden = true;
      try {
        const core = await getQuestions(catalog.courses.filter(c => c.group === "Core").map(c => c.slug));
        const domainSlugs = catalog.programs[programSelect.value];
        const domain = await getQuestions(domainSlugs);
        const corePick = shuffle(core).slice(0, 45).map(q => ({ ...q, section: "Core" }));
        const domainPick = shuffle(domain).slice(0, 15).map(q => ({ ...q, section: "Domain" }));
        questions = shuffle([...corePick, ...domainPick]).map(q => {
          const paired = shuffle(q.options.map((text, oldIndex) => ({ text, oldIndex })));
          return { ...q, options: paired.map(item => item.text), answer: paired.findIndex(item => item.oldIndex === q.answer) };
        });
        index = 0;
        Object.keys(answers).forEach(key => delete answers[key]);
        flags.clear();
        remaining = 7200;
        const clock = $("#mock-clock");
        const tick = () => {
          clock.textContent = `${String(Math.floor(remaining / 3600)).padStart(2, "0")}:${String(Math.floor(remaining % 3600 / 60)).padStart(2, "0")}:${String(remaining % 60).padStart(2, "0")}`;
          if (remaining-- <= 0) submitMock(true);
        };
        tick();
        timer = setInterval(tick, 1000);
        render();
      } catch (error) {
        console.error(error);
        area.innerHTML = '<div class="notice warning" role="alert">The mock could not be prepared. Please reload and try again.</div>';
      }
    });
  }
  function initPartB() {
    const select = $("#scenario-select");
    const editor = $("#partb-editor");
    if (!select || !editor) return;
    let scenarios = [];
    let interval = null;
    let remaining = 1800;
    let activeScenario = 0;
    let weights = [20, 25, 25, 20, 10];
    fetch("./assets/data/part-b-scenarios.json").then(response => {
      if (!response.ok) throw new Error("Scenarios could not be loaded.");
      return response.json();
    }).then(data => {
      scenarios = data;
      select.innerHTML = data.map((item, i) => `<option value="${i}">${escapeHtml(item.title)}</option>`).join("");
      activeScenario = Number(select.value);
      editor.value = state.partBDrafts[String(activeScenario)] ?? state.partBDraft ?? "";
      showScenario();
      updateWords();
    }).catch(error => {
      console.error(error);
      $("#scenario-prompt").textContent = "Practice scenarios could not be loaded. Reload while online.";
    });
    function showScenario() {
      const item = scenarios[Number(select.value)] || scenarios[0];
      $("#scenario-prompt").innerHTML = item ? `<h2>${escapeHtml(item.title)}</h2><p>${escapeHtml(item.prompt)}</p>` : "";
    }
    select.addEventListener("change", () => {
      state.partBDrafts[String(activeScenario)] = editor.value;
      activeScenario = Number(select.value);
      editor.value = state.partBDrafts[String(activeScenario)] || "";
      showScenario();
      if (interval) clearInterval(interval);
      interval = null;
      remaining = 1800;
      $("#partb-clock").textContent = "30:00";
      updateWords();
    });
    const updateWords = () => {
      const count = editor.value.trim() ? editor.value.trim().split(/\s+/).length : 0;
      $("#word-count").textContent = `${count} word${count === 1 ? "" : "s"}`;
      $("#word-status").textContent = count < 300 ? "Below suggested range" : count > 600 ? "Above suggested range" : "Within suggested range";
      state.partBDraft = editor.value;
      state.partBDrafts[String(Number(select.value))] = editor.value;
      saveState();
    };
    editor.addEventListener("input", updateWords);
    updateWords();
    const rubric = $("#rubric-controls");
    const labels = ["C1 · Task understanding", "C2 · Context and constraints", "C3 · Clarity and structure", "C4 · Verification and quality", "C5 · Responsible use"];
    rubric.innerHTML = labels.map((label, i) => `<label class="rubric-row"><span>${label} (${weights[i]} marks)</span><select data-rubric="${i}" aria-label="${label} self-rating"><option value="0">0 · Not demonstrated</option><option value="1">1 · Limited</option><option value="2">2 · Developing</option><option value="3">3 · Strong</option><option value="4">4 · Excellent</option></select></label>`).join("");
    const updateRubric = () => {
      const total = $$("[data-rubric]", rubric).reduce((sum, item) => sum + weights[Number(item.dataset.rubric)] * Number(item.value) / 4, 0);
      const band = total >= 80 ? "Distinguished" : total >= 65 ? "Proficient" : total >= 50 ? "Competent" : "Not yet competent";
      $("#rubric-total").textContent = `Estimated self-check: ${total.toFixed(1)} / 100 · ${band}`;
    };
    rubric.addEventListener("change", updateRubric);
    $("#save-partb").addEventListener("click", () => {
      state.partBDraft = editor.value;
      state.partBDrafts[String(Number(select.value))] = editor.value;
      markActivity();
      saveState();
      $("#word-status").textContent = "Draft saved on this device";
    });
    $("#start-partb").addEventListener("click", () => {
      if (interval) clearInterval(interval);
      remaining = 1800;
      const clock = $("#partb-clock");
      const tick = () => {
        clock.textContent = `${String(Math.floor(remaining / 60)).padStart(2, "0")}:${String(remaining % 60).padStart(2, "0")}`;
        if (remaining-- <= 0) {
          clearInterval(interval);
          interval = null;
          clock.textContent = "Time is up";
        }
      };
      tick();
      interval = setInterval(tick, 1000);
    });
  }
  function initProgress() {
    if (!$("#stat-answered")) return;
    const answerRows = Object.values(state.answers);
    const answered = answerRows.filter(a => a && a.at);
    const correct = answered.filter(a => a.correct).length;
    $("#stat-answered").textContent = answered.length;
    $("#stat-correct").textContent = `${answered.length ? Math.round(correct / answered.length * 100) : 0}%`;
    let streak = 0;
    const days = new Set(state.activityDays);
    const cursor = new Date();
    while (days.has(cursor.toISOString().slice(0, 10))) {
      streak++;
      cursor.setDate(cursor.getDate() - 1);
    }
    $("#stat-streak").textContent = `${streak} day${streak === 1 ? "" : "s"}`;
    const history = $("#progress-history");
    history.innerHTML = state.history.length ? `<table class="result-table"><thead><tr><th>Date</th><th>Session</th><th>Score</th></tr></thead><tbody>${state.history.map(row => `<tr><td>${escapeHtml(new Date(row.date).toLocaleDateString())}</td><td>${escapeHtml(row.type)}</td><td>${row.correct}/${row.total} (${row.percent}%)</td></tr>`).join("")}</tbody></table><p>Bookmarks saved: ${state.bookmarks.length}</p>` : "No sessions yet. Try a practice set to begin.";
    $("#export-data").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify({ version: 1, exportedAt: new Date().toISOString(), data: state }, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = "skillsprint-progress.json";
      link.click();
      URL.revokeObjectURL(url);
      $("#backup-status").textContent = "JSON export downloaded.";
    });
    $("#import-data").addEventListener("change", async event => {
      const file = event.target.files?.[0];
      if (!file) return;
      try {
        if (file.size > 2000000) throw new Error("That file is larger than the 2 MB import limit.");
        const data = JSON.parse(await file.text());
        const imported = data?.data;
        const record = value => value !== null && typeof value === "object" && !Array.isArray(value);
        const validAnswers = record(imported?.answers) && Object.values(imported.answers).every(answer =>
          record(answer) && typeof answer.correct === "boolean" &&
          (answer.selected === null || Number.isInteger(answer.selected) && answer.selected >= 0 && answer.selected <= 3) &&
          typeof answer.at === "string"
        );
        const validHistory = Array.isArray(imported?.history) && imported.history.every(row =>
          record(row) && typeof row.date === "string" && typeof row.type === "string" &&
          Number.isFinite(row.total) && Number.isFinite(row.correct) && Number.isFinite(row.percent)
        );
        if (data?.version !== 1 || !record(imported) || !validAnswers || !record(imported.checks) ||
            !Array.isArray(imported.bookmarks) || imported.bookmarks.some(id => typeof id !== "string") ||
            !validHistory || !Array.isArray(imported.activityDays) ||
            imported.activityDays.some(day => typeof day !== "string") ||
            (imported.partBDraft !== undefined && typeof imported.partBDraft !== "string") ||
            (imported.partBDrafts !== undefined && (!record(imported.partBDrafts) || Object.values(imported.partBDrafts).some(draft => typeof draft !== "string")))) {
          throw new Error("This file is not a valid SkillSprint progress export.");
        }
        state = { ...emptyState(), ...imported };
        if (!saveState()) throw new Error("The browser could not save imported progress.");
        $("#backup-status").textContent = "Progress imported. Reloading to refresh the dashboard.";
        setTimeout(() => location.reload(), 500);
      } catch (error) {
        $("#backup-status").textContent = error.message || "Could not import that file.";
      } finally {
        event.target.value = "";
      }
    });
    const clearConfirmation = $("#clear-confirm");
    $("#clear-data").addEventListener("click", () => { clearConfirmation.hidden = false; });
    $("#cancel-clear").addEventListener("click", () => { clearConfirmation.hidden = true; });
    $("#confirm-clear").addEventListener("click", () => {
      state = emptyState();
      saveState();
      location.reload();
    });
  }
  function initShare() {
    const button = $("#share-site");
    if (!button) return;
    button.addEventListener("click", async () => {
      const shareData = { title: "SkillSprint NSCT", text: "Free, independent NSCT 2027 practice for computing and IT students.", url: location.href };
      try {
        if (navigator.share) await navigator.share(shareData);
        else showShareFallback(shareData);
      } catch (error) {
        if (error.name !== "AbortError") {
          console.warn("Native share was unavailable.", error);
          showShareFallback(shareData);
        }
      }
    });
  }
  function showShareFallback(shareData) {
    let link = $("#share-fallback");
    if (!link) {
      link = document.createElement("a");
      link.id = "share-fallback";
      link.className = "text-link";
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = "Open WhatsApp share";
      buttonAfterShare(link);
    }
    link.href = `https://wa.me/?text=${encodeURIComponent(`${shareData.text} ${shareData.url}`)}`;
  }
  function buttonAfterShare(link) {
    $("#share-site")?.insertAdjacentElement("afterend", link);
  }
  init();
})();
