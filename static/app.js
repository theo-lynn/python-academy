/* Pandas Academy front-end */
(function () {
  "use strict";

  const state = {
    modules: [],
    lessons: [],      // flat list in order
    progress: {},     // lesson_id -> true
    current: null,    // lesson id
  };

  const el = (id) => document.getElementById(id);

  /* ---------------- editor abstraction (CodeMirror or textarea) ------------ */
  function makeEditor(container, value, opts) {
    opts = opts || {};
    if (window.CodeMirror) {
      const cm = CodeMirror(container, {
        value: value || "",
        mode: "python",
        theme: "material-darker",
        lineNumbers: true,
        indentUnit: 4,
        tabSize: 4,
        readOnly: opts.readOnly || false,
        viewportMargin: opts.autoHeight ? Infinity : 10,
      });
      return {
        get: () => cm.getValue(),
        set: (v) => cm.setValue(v),
        focus: () => cm.focus(),
        onKey: (fn) => cm.on("keydown", (_, e) => fn(e)),
        refresh: () => cm.refresh(),
        cm,
      };
    }
    // Fallback: plain textarea
    const ta = document.createElement("textarea");
    ta.className = "fallback-editor";
    ta.value = value || "";
    ta.readOnly = !!opts.readOnly;
    ta.spellcheck = false;
    container.appendChild(ta);
    ta.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        e.preventDefault();
        const s = ta.selectionStart, en = ta.selectionEnd;
        ta.value = ta.value.slice(0, s) + "    " + ta.value.slice(en);
        ta.selectionStart = ta.selectionEnd = s + 4;
      }
    });
    return {
      get: () => ta.value,
      set: (v) => { ta.value = v; },
      focus: () => ta.focus(),
      onKey: (fn) => ta.addEventListener("keydown", fn),
      refresh: () => {},
    };
  }

  let mainEditor = null;
  let exampleEditor = null;

  /* ---------------- code persistence -------------------------------------- */
  const codeKey = (id) => "pa_code_" + id;
  function savedCode(id) { return localStorage.getItem(codeKey(id)); }
  function saveCode(id, code) { localStorage.setItem(codeKey(id), code); }

  /* ---------------- API --------------------------------------------------- */
  async function api(path, body) {
    const res = await fetch(path, {
      method: body ? "POST" : "GET",
      headers: { "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined,
    });
    return res.json();
  }

  /* ---------------- sidebar ----------------------------------------------- */
  function renderSidebar() {
    const nav = el("sidebar");
    nav.innerHTML = "";
    state.modules.forEach((m) => {
      const title = document.createElement("div");
      title.className = "module-title";
      title.textContent = m.title;
      nav.appendChild(title);
      m.lessons.forEach((ls) => {
        const link = document.createElement("div");
        link.className = "lesson-link";
        link.dataset.id = ls.id;
        const isChallenge = ls.kind === "challenge";
        if (isChallenge) link.classList.add("challenge");
        if (ls.id === state.current) link.classList.add("active");
        if (state.progress[ls.id]) link.classList.add("done");
        const tick = state.progress[ls.id] ? "✓" : (isChallenge ? "★" : "");
        link.innerHTML = `<span class="tick">${tick}</span><span class="lesson-name"></span>`;
        link.querySelector(".lesson-name").textContent = ls.title;
        link.addEventListener("click", () => loadLesson(ls.id));
        nav.appendChild(link);
      });
    });
  }

  function updateProgressBar() {
    const done = Object.keys(state.progress).filter((k) => state.progress[k]).length;
    const total = state.lessons.length;
    el("progressBar").style.width = total ? (100 * done / total) + "%" : "0%";
    el("progressText").textContent = `${done} / ${total}`;
  }

  /* ---------------- lesson rendering -------------------------------------- */
  function lessonById(id) { return state.lessons.find((l) => l.id === id); }
  function moduleOf(id) {
    return state.modules.find((m) => m.lessons.some((l) => l.id === id));
  }

  function loadLesson(id) {
    const ls = lessonById(id);
    if (!ls) return;
    state.current = id;
    localStorage.setItem("pa_current", id);

    const mod = moduleOf(id);
    const isChallenge = ls.kind === "challenge";
    const header = el("lessonHeader");
    header.className = "lesson-header" + (isChallenge ? " challenge" : "");
    const badge = isChallenge ? '<span class="badge-challenge">★ Challenge</span>' : "";
    header.innerHTML =
      `<div class="crumbs">${escapeHtml(mod.title)}</div><h1>${escapeHtml(ls.title)}${badge}</h1>`;
    el("concept").innerHTML = ls.concept;
    el("instructions").innerHTML = ls.instructions;

    // hint
    el("hint").classList.add("hidden");
    el("hintBtn").textContent = "Show hint";
    if (ls.hint) {
      el("hintBtn").style.display = "";
      el("hint").textContent = ls.hint;
    } else {
      el("hintBtn").style.display = "none";
    }

    // "what's provided" note
    el("datasetsNote").innerHTML = ls.provides
      ? ls.provides
      : "Pure Python — <code>import</code> anything from the standard library you need.";

    // example editor (hidden for challenges / lessons with no example)
    const exampleBlock = document.querySelector(".example-block");
    el("exampleEditor").innerHTML = "";
    el("exampleOutput").textContent = "";
    if (ls.example && ls.example.trim()) {
      exampleBlock.style.display = "";
      exampleEditor = makeEditor(el("exampleEditor"), ls.example, { autoHeight: true });
    } else {
      exampleBlock.style.display = "none";
      exampleEditor = null;
    }

    // main editor
    el("editor").innerHTML = "";
    el("output").textContent = "";
    el("resultBanner").classList.add("hidden");
    const start = savedCode(id) != null ? savedCode(id) : (ls.starter || "");
    mainEditor = makeEditor(el("editor"), start, {});
    mainEditor.onKey((e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); runCode(); }
    });
    setTimeout(() => {
      mainEditor.refresh();
      if (exampleEditor) exampleEditor.refresh();
      mainEditor.focus();
    }, 30);

    // nav button states
    el("prevBtn").disabled = ls._idx === 0;
    el("nextBtn").disabled = ls._idx === state.lessons.length - 1;

    // active sidebar highlight
    document.querySelectorAll(".lesson-link").forEach((n) => {
      n.classList.toggle("active", n.dataset.id === id);
    });
  }

  /* ---------------- output rendering -------------------------------------- */
  function renderRun(target, data) {
    const node = el(target);
    if (!data.ok) {
      node.innerHTML = `<span class="err">${escapeHtml(data.error || "Error")}</span>`;
      return;
    }
    let parts = [];
    if (data.stdout) parts.push(escapeHtml(data.stdout.replace(/\n$/, "")));
    if (data.result != null) parts.push(escapeHtml(data.result));
    node.textContent = "";
    node.innerHTML = parts.length ? parts.join("\n") :
      `<span class="muted">(ran with no output — assign to a variable or write its name on the last line to display it)</span>`;
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  }

  /* ---------------- actions ----------------------------------------------- */
  async function runExample() {
    if (!exampleEditor) return;
    const data = await api("/api/run", { lesson_id: state.current, code: exampleEditor.get() });
    renderRun("exampleOutput", data);
  }

  async function runCode() {
    saveCode(state.current, mainEditor.get());
    el("resultBanner").classList.add("hidden");
    const data = await api("/api/run", { lesson_id: state.current, code: mainEditor.get() });
    renderRun("output", data);
  }

  async function checkCode() {
    saveCode(state.current, mainEditor.get());
    const data = await api("/api/check", { lesson_id: state.current, code: mainEditor.get() });
    const banner = el("resultBanner");
    banner.classList.remove("hidden", "pass", "fail");
    if (data.passed) {
      banner.classList.add("pass");
      banner.textContent = "✓ " + data.message;
      markDone(state.current);
    } else {
      banner.classList.add("fail");
      banner.textContent = "✗ " + (data.message || "Not quite.");
    }
    // detailed output
    const out = el("output");
    if (data.passed) {
      out.innerHTML = `<span class="muted">Lesson complete. Click “Next lesson →”.</span>`;
    } else if (data.expected_repr || data.got_repr) {
      out.innerHTML =
        `<div class="diff-box">` +
        `<div><div class="lbl">Your result</div><pre>${escapeHtml(data.got_repr || "(none)")}</pre></div>` +
        `<div><div class="lbl">Expected</div><pre>${escapeHtml(data.expected_repr || "")}</pre></div>` +
        `</div>`;
    } else {
      out.innerHTML = `<span class="muted">${escapeHtml(data.message || "")}</span>`;
    }
  }

  async function markDone(id) {
    state.progress[id] = true;
    const data = await api("/api/progress", { lesson_id: id, completed: true });
    state.progress = data.progress;
    document.querySelectorAll(".lesson-link").forEach((n) => {
      if (n.dataset.id === id) {
        n.classList.add("done");
        n.querySelector(".tick").textContent = "✓";
      }
    });
    updateProgressBar();
  }

  function showSolution() {
    const ls = lessonById(state.current);
    mainEditor.set(ls.solution);
    el("resultBanner").classList.remove("hidden", "pass");
    el("resultBanner").classList.add("fail");
    el("resultBanner").textContent = "Solution loaded — read it, then press Run, then Check.";
  }

  function resetCode() {
    const ls = lessonById(state.current);
    mainEditor.set(ls.starter || "");
    saveCode(state.current, ls.starter || "");
    el("output").textContent = "";
    el("resultBanner").classList.add("hidden");
  }

  function go(delta) {
    const ls = lessonById(state.current);
    const next = state.lessons[ls._idx + delta];
    if (next) loadLesson(next.id);
  }

  async function resetProgress() {
    if (!confirm("Clear all lesson progress?")) return;
    const data = await api("/api/progress/reset", {});
    state.progress = data.progress;
    renderSidebar();
    updateProgressBar();
  }

  /* ---------------- init -------------------------------------------------- */
  async function init() {
    const data = await api("/api/curriculum");
    state.modules = data.modules;
    state.progress = data.progress || {};
    state.lessons = [];
    state.modules.forEach((m) => m.lessons.forEach((l) => {
      l._idx = state.lessons.length;
      state.lessons.push(l);
    }));

    renderSidebar();
    updateProgressBar();

    el("runBtn").addEventListener("click", runCode);
    el("checkBtn").addEventListener("click", checkCode);
    el("solutionBtn").addEventListener("click", showSolution);
    el("resetCodeBtn").addEventListener("click", resetCode);
    el("runExampleBtn").addEventListener("click", runExample);
    el("hintBtn").addEventListener("click", () => el("hint").classList.toggle("hidden"));
    el("prevBtn").addEventListener("click", () => go(-1));
    el("nextBtn").addEventListener("click", () => go(1));
    el("resetBtn").addEventListener("click", resetProgress);

    // Collapsible sidebar (persisted)
    function setSidebar(collapsed) {
      document.body.classList.toggle("sidebar-collapsed", collapsed);
      localStorage.setItem("pa_sidebar_collapsed", collapsed ? "1" : "0");
      if (mainEditor) setTimeout(() => mainEditor.refresh(), 30);
    }
    setSidebar(localStorage.getItem("pa_sidebar_collapsed") === "1");
    el("sidebarToggle").addEventListener("click", () =>
      setSidebar(!document.body.classList.contains("sidebar-collapsed")));
    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && (e.key === "b" || e.key === "B")) {
        e.preventDefault();
        setSidebar(!document.body.classList.contains("sidebar-collapsed"));
      }
    });

    const startId = localStorage.getItem("pa_current");
    loadLesson(startId && lessonById(startId) ? startId : state.lessons[0].id);
  }

  init();
})();
