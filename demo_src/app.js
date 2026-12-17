/* Restrained Luxury Interactive App — Motion Physics + Progressive Disclosure */

export async function bootApp(DATA, initWebGLScenes) {
  let THREE = null;
  let motion = null;
  try {
    [THREE, motion] = await Promise.all([
      import("https://esm.sh/three@0.170.0"),
      import("https://esm.sh/motion@11.15.0"),
    ]);
  } catch (err) {
    console.warn("CDN fallback:", err);
  }

  const scenes = THREE
    ? initWebGLScenes(THREE)
    : { backdrop: { setMode: () => {} }, compass: { updateState: () => {} } };

  // Dim WebGL backdrop gently on scroll so glass cards remain ultra-legible below the hero
  const backdropEl = document.getElementById("webgl-backdrop");
  function syncBackdropScroll() {
    if (!backdropEl) return;
    const frac = Math.min(1, window.scrollY / Math.max(1, window.innerHeight * 0.95));
    backdropEl.style.opacity = String((1.0 - frac * 0.56).toFixed(3));
  }
  window.addEventListener("scroll", syncBackdropScroll, { passive: true });
  syncBackdropScroll();

  // Subtle Motion entrances (never leave content stuck invisible)
  if (motion && motion.animate && motion.inView) {
    document.querySelectorAll(".hero-card, .scene-dock").forEach((el, idx) => {
      motion.animate(
        el,
        { opacity: [0.2, 1], y: [18, 0] },
        { duration: 0.75, delay: 0.06 + idx * 0.1, easing: [0.22, 1, 0.36, 1] }
      );
    });
    document.querySelectorAll(".reveal").forEach((el) => {
      motion.inView(
        el,
        () => {
          motion.animate(
            el,
            { opacity: [0.35, 1], y: [18, 0] },
            { duration: 0.55, easing: [0.22, 1, 0.36, 1] }
          );
        },
        { amount: "some" }
      );
    });
  }

  // --- 1. Hero 3-Mode 3D Switcher ---
  const DOCK_COPY = {
    prompt:
      "Prompt Memory prepends instruction tokens before Layer 0—highest accuracy (80.0%), at +38 input tokens per turn.",
    steering:
      "Activation Steering sends zero preference text and nudges Layer 22 with one vector (+40 pp conciseness, 0 extra tokens).",
    interference:
      "Adding two vectors at once (L22 + L24) bends trajectories into conflict—dropping multi-preference accuracy to 8.3%.",
  };

  const dockBtns = document.querySelectorAll(".dock-btn");
  const dockCaption = document.getElementById("dock-caption");

  function setHeroMode(mode) {
    dockBtns.forEach((b) => b.classList.toggle("active", b.dataset.mode === mode));
    scenes.backdrop.setMode(mode);
    if (dockCaption && DOCK_COPY[mode]) {
      dockCaption.textContent = DOCK_COPY[mode];
      if (motion && motion.animate) {
        motion.animate(dockCaption, { opacity: [0.35, 1] }, { duration: 0.25 });
      }
    }
  }
  dockBtns.forEach((b) => b.addEventListener("click", () => setHeroMode(b.dataset.mode)));
  setHeroMode("steering");

  // --- 2. Interactive 3D Steering Dial (Real Qwen3-8B Validation Sweep) ---
  const RAW_NORMS = {
    concise: { 16: 27.4, 20: 46.1, 22: 71.9, 24: 97.8 },
    structured: { 16: 22.9, 20: 55.1, 22: 97.0, 24: 139.0 },
    expand_acronyms: { 16: 16.5, 20: 33.9, 22: 45.4, 24: 56.9 },
  };

  const ZERO_ALPHA_REF = {
    concise: { joint: 0.25, adh: 0.25, task: 1.0 },
    structured: { joint: 0.375, adh: 0.725, task: 0.575 },
    expand_acronyms: { joint: 0.475, adh: 0.575, task: 0.9 },
  };

  let labPref = "concise";
  let labLayer = 22;
  let labAlpha = 1.5;

  const prefPills = document.querySelectorAll("[data-lab-pref]");
  const layerPills = document.querySelectorAll("[data-lab-layer]");
  const alphaSlider = document.getElementById("alpha-slider");
  const alphaVal = document.getElementById("alpha-val");
  const normVal = document.getElementById("compass-norm");
  const rJoint = document.getElementById("r-joint");
  const rAdh = document.getElementById("r-adh");
  const rTask = document.getElementById("r-task");
  const labOneLiner = document.getElementById("lab-one-liner");

  function updateLab() {
    prefPills.forEach((b) => b.classList.toggle("active", b.dataset.labPref === labPref));
    layerPills.forEach((b) => b.classList.toggle("active", Number(b.dataset.labLayer) === labLayer));
    if (alphaVal) alphaVal.textContent = `alpha = ${labAlpha.toFixed(2)}`;

    const norm = RAW_NORMS[labPref][labLayer] || 50;
    if (normVal) normVal.textContent = `L${labLayer} ||v|| = ${norm.toFixed(1)}`;

    let joint = 0;
    let adh = 0;
    let task = 1;
    if (labAlpha === 0) {
      const ref = ZERO_ALPHA_REF[labPref];
      joint = ref.joint;
      adh = ref.adh;
      task = ref.task;
    } else {
      const rec = DATA.tuning_sweep.find(
        (r) =>
          r.preference === labPref &&
          Number(r.layer) === labLayer &&
          Math.abs(Number(r.alpha) - labAlpha) < 0.01
      );
      if (rec) {
        joint = rec.joint_success;
        adh = rec.preference_adherence;
        task = rec.task_correctness;
      }
    }

    if (rJoint) {
      rJoint.textContent = `${(joint * 100).toFixed(1)}%`;
      rJoint.style.color = joint >= 0.75 ? "var(--champagne)" : "var(--ink-1)";
    }
    if (rAdh) rAdh.textContent = `${(adh * 100).toFixed(1)}%`;
    if (rTask) {
      rTask.textContent = `${(task * 100).toFixed(1)}%`;
      rTask.style.color = task < 0.8 ? "var(--rose)" : "var(--ink-1)";
    }

    if (labOneLiner) {
      if (labAlpha === 0) {
        labOneLiner.textContent =
          "Zero-coefficient control: hooks are an exact no-op, reproducing Baseline token-for-token.";
      } else if (labPref === "concise" && labLayer === 22 && labAlpha >= 1.5) {
        labOneLiner.textContent =
          "Validation optimum: 91.7% joint success with 100% factual accuracy and zero instruction text.";
      } else if (labPref === "concise" && labLayer === 24) {
        labOneLiner.textContent =
          "At late Layer 24 (||v|| = 97.8), steering becomes less precise than Layer 22—demonstrating strong layer sensitivity.";
      } else if (labPref === "structured" && labLayer === 24 && labAlpha === 1.0) {
        labOneLiner.textContent =
          "Validation optimum: 83.3% structured adherence; higher alpha at late layers begins eroding facts.";
      } else if (labPref === "expand_acronyms") {
        labOneLiner.textContent =
          "Ceiling at 50%: acronym expansion needs lexical recall, so our Hybrid router keeps it as text.";
      } else {
        labOneLiner.textContent =
          "Adjust layer and alpha to see how mid-layer steering balances style adherence against factual retention.";
      }
    }

    scenes.compass.updateState({
      alpha: labAlpha,
      normScale: Math.min(1.6, norm / 90.0),
      taskScore: task,
    });
  }

  prefPills.forEach((b) =>
    b.addEventListener("click", () => {
      labPref = b.dataset.labPref;
      const spec = DATA.steering_config.specs[labPref];
      if (spec) {
        labLayer = spec.layer;
        labAlpha = spec.alpha;
        if (alphaSlider) alphaSlider.value = String(labAlpha);
      }
      updateLab();
    })
  );
  layerPills.forEach((b) =>
    b.addEventListener("click", () => {
      labLayer = Number(b.dataset.labLayer);
      updateLab();
    })
  );
  if (alphaSlider) {
    alphaSlider.addEventListener("input", () => {
      labAlpha = Number(alphaSlider.value);
      updateLab();
    });
  }
  updateLab();

  // --- 3. Restrained Monochrome-Champagne Evidence Chart ---
  const t1 = DATA.track1_single_summary.methods;
  const t1m = DATA.track1_multi_summary.methods;
  const t2 = DATA.track2_e2e_summary.generation_summary.methods;

  const METHOD_STYLES = [
    { key: "selective_text", label: "Selective Text", fill: "linear-gradient(90deg, #e4e8f0, #cbd5e1)", focus: true },
    { key: "hybrid", label: "Hybrid Policy", fill: "linear-gradient(90deg, #e0b887, #c99d68)", focus: true },
    { key: "full_profile", label: "Full Profile", fill: "linear-gradient(90deg, #8e98a8, #707a8a)", focus: false },
    { key: "steering", label: "Pure Steering", fill: "linear-gradient(90deg, #b89872, #967754)", focus: true },
    { key: "baseline", label: "Baseline", fill: "linear-gradient(90deg, #4b5362, #383f4c)", focus: false },
  ];

  const VIEWS = {
    single: {
      note: "Track 1 Single-Preference (n = 120): Selective Text leads overall (80.0%); Pure Steering beats Baseline by +14.2 pp with zero prompt tokens.",
      rows: METHOD_STYLES.map((m) => ({
        ...m,
        val: t1[m.key].joint_success.rate,
        meta: `${t1[m.key].tokens.mean_input_tokens.toFixed(0)} in tok`,
      })),
    },
    concise: {
      note: "Stylistic vs. Lexical Split — Concise (n = 40): Pure Steering jumps +40.0 pp over Baseline while keeping 97.5% task accuracy.",
      rows: METHOD_STYLES.map((m) => ({
        ...m,
        val: t1[m.key].by_preference.concise.joint_success.rate,
        meta: `Task ${(t1[m.key].by_preference.concise.task_correctness.rate * 100).toFixed(0)}%`,
      })),
    },
    ood: {
      note: "Held-Out Unseen Task Family — Option Comparison (n = 30): Steering drops -27.8 pp out-of-distribution; Selective Text holds at 73.3%.",
      rows: METHOD_STYLES.map((m) => ({
        ...m,
        val: t1[m.key].transfer.unseen_ood_task_family.rate,
        meta: `${(t1[m.key].transfer.transfer_gap_ood_minus_seen * 100).toFixed(1)} pp gap`,
      })),
    },
    e2e: {
      note: "Track 2 End-to-End Multi-Session (n = 90 task turns): Hybrid (84.4%) matches Selective Text (83.3%, p = 1.0) while saving -18.3 input tokens/turn.",
      rows: METHOD_STYLES.map((m) => ({
        ...m,
        val: t2[m.key].joint_success.rate,
        meta: `${t2[m.key].tokens.mean_input_tokens.toFixed(0)} in tok`,
      })),
    },
  };

  const viewBtns = document.querySelectorAll("[data-view]");
  const chartNote = document.getElementById("chart-note");
  const barsList = document.getElementById("bars-list");

  function renderView(key) {
    viewBtns.forEach((b) => b.classList.toggle("active", b.dataset.view === key));
    const v = VIEWS[key];
    if (!v || !barsList) return;
    if (chartNote) chartNote.textContent = v.note;
    const sortedRows = [...v.rows].sort((a, b) => b.val - a.val);
    barsList.innerHTML = sortedRows
      .map(
        (r) => `
      <div class="bar-line">
        <div class="bar-name ${r.focus ? "is-focus" : ""}">${escapeHtml(r.label)}</div>
        <div class="bar-rail">
          <div class="bar-inner" style="width:${Math.max(8, r.val * 100).toFixed(1)}%;background:${r.fill};color:${r.key === "baseline" ? "#e4e8f0" : "#06070a"}">
            ${(r.val * 100).toFixed(1)}%
          </div>
        </div>
        <div class="bar-note">${escapeHtml(r.meta)}</div>
      </div>`
      )
      .join("");
  }
  viewBtns.forEach((b) => b.addEventListener("click", () => renderView(b.dataset.view)));
  renderView("single");

  // --- 4. Focused 2-Up Real Qwen3-8B Multi-Session Replay ---
  const SCENARIO_LABELS = {
    ms_A_persist_concise_01: "Persistence & OOD Transfer — Always keep responses concise",
    ms_B_override_expand_acronyms_01: "One-Shot Exception — Suppress acronym expansion for 1 turn only",
    ms_C_cancel_structured_01: "Explicit Cancellation — Disable bullet-list preference cleanly",
    ms_E_isolation_expand_acronyms_01: "Cross-User Isolation — Alice's memory never leaks to Bob",
  };

  const METHOD_NAMES = {
    baseline: "Baseline",
    full_profile: "Full Profile",
    selective_text: "Selective Text",
    steering: "Activation Steering",
    hybrid: "Hybrid Policy",
  };

  const scenarioSelect = document.getElementById("scenario-select");
  const sessionSteps = document.getElementById("session-steps");
  const promptStrip = document.getElementById("prompt-strip");
  const compareTwo = document.getElementById("compare-two");
  const allMethodsWrap = document.getElementById("all-methods-body");

  const scenarioIds = Object.keys(DATA.scenarios);
  let activeSid = scenarioIds[0];
  let activeTidx = 1;
  let leftMethod = "selective_text";
  let rightMethod = "steering";

  if (scenarioSelect) {
    scenarioSelect.innerHTML = scenarioIds
      .map((sid) => `<option value="${sid}">${escapeHtml(SCENARIO_LABELS[sid] || sid)}</option>`)
      .join("");
    scenarioSelect.addEventListener("change", () => {
      activeSid = scenarioSelect.value;
      const sc = DATA.scenarios[activeSid];
      const firstTask = sc.turns.findIndex((t) => t.is_task_turn);
      activeTidx = firstTask >= 0 ? firstTask : 0;
      renderReplay();
    });
  }

  function highlight(text, turn) {
    let safe = escapeHtml(text);
    for (const spec of turn.target_acronyms || []) {
      for (const exp of spec.accepted_expansions || []) {
        const re = new RegExp(`(${exp.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi");
        safe = safe.replace(re, "<mark>$1</mark>");
      }
    }
    return safe;
  }

  function buildMethodCard(methodKey, exId, turn, slot) {
    const gen = DATA.generations.find((g) => g.example_id === exId && g.method === methodKey);
    const ev = DATA.evaluations.find((e) => e.example_id === exId && e.method === methodKey);
    if (!gen || !ev) return "";

    const wc = (gen.response_text || "").trim().split(/\s+/).filter(Boolean).length;
    const mechanism = gen.applied_preferences_steered.length
      ? `Vector: ${gen.applied_preferences_steered.map((p) => `${p} @ L${gen.steering_layers[p]}`).join(", ")}`
      : gen.applied_preferences_text.length
      ? `Prompt: ${gen.applied_preferences_text.join(", ")}`
      : "No preference applied";

    const selectHtml = slot
      ? `<select class="clean-select method-pick" data-slot="${slot}" aria-label="Choose method">
          ${Object.entries(METHOD_NAMES)
            .map(([k, v]) => `<option value="${k}" ${k === methodKey ? "selected" : ""}>${v}</option>`)
            .join("")}
        </select>`
      : `<strong style="font-size:14px;color:var(--ink-1)">${escapeHtml(METHOD_NAMES[methodKey])}</strong>`;

    const isIsolatedCheck =
      turn.expected_active_preferences.length === 0 &&
      gen.applied_preferences_text.length === 0 &&
      gen.applied_preferences_steered.length === 0;
    const badgeClass = ev.joint_success ? "pass" : isIsolatedCheck ? "pass" : "fail";
    const badgeLabel = ev.joint_success
      ? "PASS"
      : isIsolatedCheck
      ? "0 LEAK (ISOLATED)"
      : "FAIL";

    return `
      <div class="glass glass-dark compare-card">
        <div class="compare-head">
          ${selectHtml}
          <span class="status-tag ${badgeClass}">${badgeLabel}</span>
        </div>
        <div class="model-text">${highlight(gen.response_text, turn)}</div>
        <div class="card-foot">
          <span><strong>${escapeHtml(mechanism)}</strong></span>
          <span><strong>${gen.input_tokens}</strong> in &bull; <strong>${wc}</strong> words &bull; <strong>${gen.ttft_ms.toFixed(0)} ms</strong> TTFT</span>
        </div>
      </div>`;
  }

  function formatUserLabel(rawId) {
    if (/^alice/i.test(rawId)) return "Alice";
    if (/^bob/i.test(rawId)) return "Bob";
    return "User A";
  }

  function renderReplay() {
    const sc = DATA.scenarios[activeSid];
    if (!sc || !sessionSteps || !promptStrip || !compareTwo) return;

    sessionSteps.innerHTML = sc.turns
      .map((t, idx) => {
        const sep = idx < sc.turns.length - 1 ? `<span class="sess-sep">&rarr;</span>` : "";
        return `<button class="sess-btn ${idx === activeTidx ? "active" : ""}" data-tidx="${idx}">
          S${t.session_index} &middot; ${escapeHtml(formatUserLabel(t.user_id))}
        </button>${sep}`;
      })
      .join("");

    sessionSteps.querySelectorAll(".sess-btn").forEach((b) => {
      b.addEventListener("click", () => {
        activeTidx = Number(b.dataset.tidx);
        renderReplay();
      });
    });

    const turn = sc.turns[activeTidx];
    const trace = DATA.traces.find(
      (tr) =>
        tr.scenario_id === activeSid &&
        tr.session_index === turn.session_index &&
        tr.method === "baseline"
    );

    const activePrefs = trace && trace.resolved_active.length ? trace.resolved_active.join(", ") : "none";
    const storedPrefs = trace && trace.stored_active.length ? trace.stored_active.join(", ") : "empty";
    const suppressed = trace && trace.suppressed.length ? trace.suppressed.join(", ") : "";

    promptStrip.innerHTML = `
      <div class="kicker" style="margin-bottom:6px">Session ${turn.session_index} &bull; ${escapeHtml(turn.task_family.replace("_", " "))}</div>
      <div class="prompt-quote">${escapeHtml(turn.utterance)}</div>
      <div class="state-line">
        <span>Extractor: <strong>${escapeHtml(trace ? trace.predicted_class : "n/a")}</strong></span>
        <span>Stored Memory: <strong>${escapeHtml(storedPrefs)}</strong></span>
        <span>Active This Turn: <strong class="accent">${escapeHtml(activePrefs)}</strong></span>
        ${suppressed ? `<span>One-Shot Suppressed: <strong class="accent">${escapeHtml(suppressed)}</strong></span>` : ""}
      </div>
    `;

    if (!turn.is_task_turn) {
      compareTwo.innerHTML = `
        <div class="glass compare-card" style="grid-column:1/-1;color:var(--ink-2)">
          This session only updates user memory (no model response needed). Select <strong>S${turn.session_index + 1}</strong> above to compare real outputs in the next fresh session.
        </div>`;
      if (allMethodsWrap) allMethodsWrap.innerHTML = "";
      return;
    }

    const exId = `${activeSid}__s${turn.session_index}`;
    compareTwo.innerHTML =
      buildMethodCard(leftMethod, exId, turn, "left") +
      buildMethodCard(rightMethod, exId, turn, "right");

    compareTwo.querySelectorAll(".method-pick").forEach((sel) => {
      sel.addEventListener("change", () => {
        if (sel.dataset.slot === "left") leftMethod = sel.value;
        else rightMethod = sel.value;
        renderReplay();
      });
    });

    if (allMethodsWrap) {
      const remaining = Object.keys(METHOD_NAMES).filter((k) => k !== leftMethod && k !== rightMethod);
      allMethodsWrap.innerHTML = `<div class="compare-two" style="margin-top:8px">${remaining
        .map((k) => buildMethodCard(k, exId, turn, null))
        .join("")}</div>`;
    }
  }

  renderReplay();
}

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}
