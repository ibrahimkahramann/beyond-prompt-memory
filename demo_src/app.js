/* Cinematic Scrollytelling Controller — Motion Choreography + 3D Physics Sandbox + Real Qwen3-8B Data */

export async function bootCinematicStory(DATA, initCinematicScene) {
  let THREE = null;
  let motion = null;
  try {
    [THREE, motion] = await Promise.all([
      import("https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js"),
      import("https://cdn.jsdelivr.net/npm/motion@11.15.0/+esm"),
    ]);
  } catch (err) {
    try {
      [THREE, motion] = await Promise.all([
        import("https://esm.sh/three@0.170.0"),
        import("https://esm.sh/motion@11.15.0"),
      ]);
    } catch (err2) {
      console.warn("CDN import fallback:", err2);
    }
  }

  const stage = THREE
    ? initCinematicScene(THREE)
    : { setChapter: () => {}, setSandbox: () => {}, setExtracted: () => {} };

  const progressBar = document.getElementById("progress-bar");
  const webglEl = document.getElementById("webgl-stage");
  const washEl = document.getElementById("story-wash");
  const railDots = Array.from(document.querySelectorAll(".rail-dot"));
  const chapters = Array.from(document.querySelectorAll("[data-chapter]"));

  let activeChapter = 0;

  function applyChapter(ch) {
    activeChapter = ch;
    stage.setChapter(ch);

    railDots.forEach((d, idx) => d.classList.toggle("active", idx === ch));

    if (washEl) {
      washEl.classList.remove("is-hero", "is-sandbox", "is-editorial");
      if (ch === 0) washEl.classList.add("is-hero");
      else if (ch === 5) washEl.classList.add("is-sandbox");
      else if (ch === 6) washEl.classList.add("is-editorial");
    }

    if (webglEl) {
      // Keep WebGL crisp & vivid throughout story and sandbox; gently recede behind long editorial transcripts
      webglEl.style.opacity = ch === 6 ? "0.22" : "1";
    }
  }

  // Smooth scroll-linked chapter detection & reading hairline
  function onScroll() {
    const maxScroll = Math.max(1, document.body.scrollHeight - window.innerHeight);
    const frac = Math.min(1, Math.max(0, window.scrollY / maxScroll));
    if (progressBar) progressBar.style.width = `${(frac * 100).toFixed(2)}%`;

    const midY = window.innerHeight * 0.48;
    let bestCh = activeChapter;
    for (const sec of chapters) {
      const rect = sec.getBoundingClientRect();
      if (rect.top <= midY && rect.bottom >= midY * 0.4) {
        bestCh = Number(sec.dataset.chapter);
      }
    }
    if (bestCh !== activeChapter) {
      applyChapter(bestCh);
    }
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  railDots.forEach((dot) => {
    dot.addEventListener("click", () => {
      const target = document.getElementById(dot.dataset.goto);
      if (target) target.scrollIntoView({ behavior: "smooth" });
    });
  });
  applyChapter(0);
  onScroll();

  // Subtle Motion editorial typography reveal
  if (motion && motion.animate && motion.inView) {
    motion.animate(
      ".hero-top",
      { opacity: [0, 1], y: [24, 0] },
      { duration: 0.9, easing: [0.22, 1, 0.36, 1] }
    );
    document.querySelectorAll(".beat-column, .sandbox-top, .editorial-header").forEach((el) => {
      motion.inView(
        el,
        () => {
          motion.animate(
            el,
            { opacity: [0.25, 1], y: [22, 0] },
            { duration: 0.7, easing: [0.22, 1, 0.36, 1] }
          );
        },
        { amount: "some" }
      );
    });
  }

  // --- Chapter 4: Interactive Contrastive Subtraction Toggle ---
  const btnSub = document.getElementById("btn-subtract");
  let isSubtracted = false;
  if (btnSub) {
    btnSub.addEventListener("click", () => {
      isSubtracted = !isSubtracted;
      stage.setExtracted(isSubtracted);
      btnSub.innerHTML = isSubtracted
        ? "<span>Reset Dual Streams (h<sub>with</sub> &amp; h<sub>without</sub>)</span>"
        : "<span>Simulate Subtraction (h<sub>with</sub> &minus; h<sub>without</sub>)</span>";
    });
  }

  // --- Chapter 5: Full-Stage Interactive 3D Vector-Field Physics Sandbox ---
  const PREF_CONFIG = {
    concise: {
      layer: 22,
      title: "Bend the stream at Layer 22.",
      defaultAlpha: 1.5,
      zeroRef: { joint: 0.25, task: 1.0 },
      narration:
        "Zero prompt text. At Layer 22, the copper force field draws streamlines cleanly inward—jumping conciseness to 91.7% validation success at 100% factual accuracy.",
      sampleAtZero:
        'Baseline (alpha=0.0): "DNS stands for Domain Name System, and it plays a crucial role in computer networking by translating human-readable domain names..." (125+ words, exceeds limit)',
      sampleAtSteer:
        'Steered @ L22 (alpha=1.5): "Domain Name System (DNS) maps hostnames to IP addresses via hierarchical resolvers and caches records using TTL." (19 words, 100% facts kept)',
    },
    structured: {
      layer: 24,
      title: "Partition the stream at Layer 24.",
      defaultAlpha: 1.0,
      zeroRef: { joint: 0.375, task: 0.575 },
      narration:
        "At Layer 24, the force field partitions the residual stream into three crisp parallel bands—eliciting structured bullet formatting (83.3% validation joint success) without prompting.",
      sampleAtZero:
        "Baseline (alpha=0.0): Unprompted prose or inconsistent headings without guaranteed bullet structure.",
      sampleAtSteer:
        "Steered @ L24 (alpha=1.0):\n- Reuses open sockets to cut handshake latency\n- Caps concurrent load to prevent DB exhaustion\n- Recycles idle connections safely.",
    },
    expand_acronyms: {
      layer: 20,
      title: "Weak lexical drift at Layer 20.",
      defaultAlpha: 1.5,
      zeroRef: { joint: 0.475, task: 0.9 },
      narration:
        "Notice the disorganized field arrows: expanding arbitrary domain acronyms (MVCC, FPGA, DNS) requires lexical recall, not a global style shift—capping validation at 50.0%.",
      sampleAtZero:
        "Baseline (alpha=0.0): Naturally expands common acronyms ~57% of the time, but misses specialized acronyms.",
      sampleAtSteer:
        "Steered @ L20 (alpha=1.5): Peaks at 50.0% adherence (100% task accuracy)—so our Hybrid router automatically keeps acronym expansion in text.",
    },
    combine: {
      layer: 22,
      title: "Collision across Layers 22 & 24.",
      defaultAlpha: 1.5,
      zeroRef: { joint: 0.083, task: 0.75 },
      narration:
        "Destructive multi-vector interference: activating Layer 22 (Concise) and Layer 24 (Structured) simultaneously twists streamlines into turbulence—collapsing multi-preference accuracy to 8.3%.",
      sampleAtZero:
        "Baseline (alpha=0.0): 8.3% multi-preference joint success, 75.0% factual task accuracy.",
      sampleAtSteer:
        'Real Failure (mp_cs_qa_01): Emits 10 telegram bullets ("- faster deployments: pre-built, tested servers..."), hits 85/75 words, drops required fact "no_drift" (54.2% task accuracy).',
    },
  };

  let sbPref = "concise";
  let sbAlpha = 1.5;

  const prefBtns = document.querySelectorAll(".pref-btn");
  const sbTitle = document.getElementById("sandbox-title");
  const sbSlider = document.getElementById("sb-alpha-slider");
  const sbAlphaLabel = document.getElementById("sb-alpha-label");
  const sbJoint = document.getElementById("sb-joint");
  const sbTask = document.getElementById("sb-task");
  const sbNarration = document.getElementById("sandbox-narration");
  const sbSample = document.getElementById("sandbox-sample");

  function updateSandbox() {
    prefBtns.forEach((b) => b.classList.toggle("active", b.dataset.pref === sbPref));
    const cfg = PREF_CONFIG[sbPref];
    if (sbTitle) sbTitle.textContent = sbAlpha === 0 ? "Zero-alpha identity control." : cfg.title;
    if (sbAlphaLabel) sbAlphaLabel.textContent = `α = ${sbAlpha.toFixed(2)}`;

    let joint = cfg.zeroRef.joint;
    let task = cfg.zeroRef.task;

    if (sbAlpha === 0) {
      joint = cfg.zeroRef.joint;
      task = cfg.zeroRef.task;
    } else if (sbPref === "combine") {
      // Empirical Track 1 Multi-Pref result scaled smoothly with alpha
      const t = Math.min(1, sbAlpha / 1.5);
      joint = 0.083;
      task = 0.75 - t * (0.75 - 0.542);
    } else {
      const rec = DATA.tuning_sweep.find(
        (r) =>
          r.preference === sbPref &&
          Number(r.layer) === cfg.layer &&
          Math.abs(Number(r.alpha) - sbAlpha) < 0.01
      );
      if (rec) {
        joint = rec.joint_success;
        task = rec.task_correctness;
      }
    }

    if (sbJoint) {
      sbJoint.textContent = `${(joint * 100).toFixed(1)}%`;
      sbJoint.className = "v " + (sbPref === "combine" || joint < 0.5 ? "warn" : "accent");
    }
    if (sbTask) {
      sbTask.textContent = `${(task * 100).toFixed(0)}%`;
      sbTask.className = "v " + (task < 0.75 ? "warn" : "");
    }
    if (sbNarration) {
      sbNarration.textContent =
        sbAlpha === 0
          ? "Zero-coefficient control (α = 0.00): steering hooks execute an exact no-op—matching Baseline token-for-token with flat, unbent streamlines."
          : cfg.narration;
    }
    if (sbSample) {
      const txt = sbAlpha === 0 ? cfg.sampleAtZero : cfg.sampleAtSteer;
      sbSample.innerHTML = `${escapeHtml(txt)}<code>Layer ${cfg.layer}${sbPref === "combine" ? " + Layer 24" : ""} &bull; α = ${sbAlpha.toFixed(2)} &bull; Qwen/Qwen3-8B (bf16)</code>`;
    }

    stage.setSandbox({
      pref: sbPref,
      layer: cfg.layer,
      alpha: sbAlpha,
    });
  }

  prefBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      sbPref = btn.dataset.pref;
      sbAlpha = PREF_CONFIG[sbPref].defaultAlpha;
      if (sbSlider) sbSlider.value = String(sbAlpha);
      updateSandbox();
    });
  });

  if (sbSlider) {
    sbSlider.addEventListener("input", () => {
      sbAlpha = Number(sbSlider.value);
      updateSandbox();
    });
  }
  updateSandbox();

  // --- Chapter 6: Borderless Editorial Findings Chart ---
  const t1 = DATA.track1_single_summary.methods;
  const t1m = DATA.track1_multi_summary.methods;
  const t2 = DATA.track2_e2e_summary.generation_summary.methods;

  const METHOD_PALETTE = [
    { key: "selective_text", label: "Selective Text", color: "#1d4ed8" },
    { key: "hybrid", label: "Hybrid Policy", color: "#1e7a5f" },
    { key: "full_profile", label: "Full Profile", color: "#525b6e" },
    { key: "steering", label: "Pure Steering", color: "#c9522b" },
    { key: "baseline", label: "Baseline", color: "#9aa3b2" },
  ];

  const ED_VIEWS = {
    single: {
      caption:
        "Track 1 Single-Preference (n = 120): Pure Steering significantly beats Baseline (+14.2 pp, p = 0.0095) with zero extra prompt tokens, while Selective Text leads overall at 80.0%.",
      rows: METHOD_PALETTE.map((m) => ({
        ...m,
        val: t1[m.key].joint_success.rate,
        meta: `${t1[m.key].tokens.mean_input_tokens.toFixed(0)} in tok`,
      })),
    },
    concise: {
      caption:
        "Stylistic Behavior — Concise (n = 40): Activation steering delivers a +40.0 pp jump over Baseline (25% -> 65%) while preserving 97.5% factual accuracy.",
      rows: METHOD_PALETTE.map((m) => ({
        ...m,
        val: t1[m.key].by_preference.concise.joint_success.rate,
        meta: `task ${(t1[m.key].by_preference.concise.task_correctness.rate * 100).toFixed(0)}%`,
      })),
    },
    ood: {
      caption:
        "Held-Out Unseen Task Family — Option Comparison (n = 30): Never seen during vector extraction or validation. Steering drops -27.8 pp out-of-distribution; Selective Text holds at 73.3%.",
      rows: METHOD_PALETTE.map((m) => ({
        ...m,
        val: t1[m.key].transfer.unseen_ood_task_family.rate,
        meta: `${(t1[m.key].transfer.transfer_gap_ood_minus_seen * 100).toFixed(1)} pp`,
      })),
    },
    multi: {
      caption:
        "Multi-Preference Composition (n = 48): Summing 2–3 vectors creates severe interference (8.3% joint, 54.2% task accuracy). Selective Text remains most resilient at 41.7% (89.6% task).",
      rows: METHOD_PALETTE.map((m) => ({
        ...m,
        val: t1m[m.key].joint_success.rate,
        meta: `task ${(t1m[m.key].task_correctness.rate * 100).toFixed(0)}%`,
      })),
    },
    e2e: {
      caption:
        "Track 2 End-to-End Multi-Session (36 Scenarios, n = 90 Task Turns): With natural-language preference extraction, Hybrid (84.4%) matches Selective Text (83.3%, p = 1.0) while saving -18.3 input tokens per turn.",
      rows: METHOD_PALETTE.map((m) => ({
        ...m,
        val: t2[m.key].joint_success.rate,
        meta: `${t2[m.key].tokens.mean_input_tokens.toFixed(0)} in tok`,
      })),
    },
  };

  const edTabs = document.querySelectorAll(".ed-tab");
  const edCaption = document.getElementById("ed-caption");
  const edBars = document.getElementById("ed-bars");

  function renderEditorialChart(key) {
    edTabs.forEach((t) => t.classList.toggle("active", t.dataset.edView === key));
    const v = ED_VIEWS[key];
    if (!v || !edBars) return;
    if (edCaption) edCaption.textContent = v.caption;

    const sorted = [...v.rows].sort((a, b) => b.val - a.val);
    edBars.innerHTML = sorted
      .map(
        (r) => `
      <div class="ed-bar-row">
        <div class="ed-bar-name">${escapeHtml(r.label)}</div>
        <div class="ed-bar-track">
          <div class="ed-bar-fill" style="width:${Math.max(4, r.val * 100).toFixed(1)}%;background:${r.color}"></div>
        </div>
        <div class="ed-bar-val">${(r.val * 100).toFixed(1)}%<span>${escapeHtml(r.meta)}</span></div>
      </div>`
      )
      .join("");
  }

  edTabs.forEach((t) => t.addEventListener("click", () => renderEditorialChart(t.dataset.edView)));
  renderEditorialChart("single");

  // --- Chapter 6: Borderless Real Qwen3-8B Multi-Session Replay (Zero <select> glitches) ---
  const SCENARIO_TITLES = {
    ms_A_persist_concise_01: "Persistence & OOD",
    ms_B_override_expand_acronyms_01: "One-Shot Exception",
    ms_C_cancel_structured_01: "Cancellation",
    ms_E_isolation_expand_acronyms_01: "Cross-User Isolation",
  };

  const METHOD_LABELS = {
    baseline: "Baseline",
    full_profile: "Full Profile",
    selective_text: "Selective Text",
    steering: "Steering",
    hybrid: "Hybrid",
  };

  const rScenarioTabs = document.getElementById("replay-scenario-tabs");
  const rSessions = document.getElementById("replay-sessions");
  const rUtterance = document.getElementById("replay-utterance");
  const rCompare = document.getElementById("replay-compare");
  const rExtra = document.getElementById("replay-extra");

  const sids = Object.keys(DATA.scenarios);
  let curSid = sids[0];
  let curTidx = 1;
  let leftM = "selective_text";
  let rightM = "steering";

  function cleanUser(raw) {
    if (/^alice/i.test(raw)) return "Alice";
    if (/^bob/i.test(raw)) return "Bob";
    return "User A";
  }

  function markAcronyms(text, turn) {
    let safe = escapeHtml(text);
    for (const spec of turn.target_acronyms || []) {
      for (const exp of spec.accepted_expansions || []) {
        const re = new RegExp(`(${exp.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi");
        safe = safe.replace(re, "<mark>$1</mark>");
      }
    }
    return safe;
  }

  function renderSplitColumn(methodKey, exId, turn, slot) {
    const gen = DATA.generations.find((g) => g.example_id === exId && g.method === methodKey);
    const ev = DATA.evaluations.find((e) => e.example_id === exId && e.method === methodKey);
    if (!gen || !ev) return "";

    const wc = (gen.response_text || "").trim().split(/\s+/).filter(Boolean).length;
    const isIsolated =
      turn.expected_active_preferences.length === 0 &&
      gen.applied_preferences_text.length === 0 &&
      gen.applied_preferences_steered.length === 0;

    const vClass = ev.joint_success || isIsolated ? "pass" : "fail";
    const vText = ev.joint_success ? "PASS" : isIsolated ? "0 LEAK · ISOLATED" : "FAIL";

    const mech = gen.applied_preferences_steered.length
      ? `Vector: ${gen.applied_preferences_steered.map((p) => `${p}@L${gen.steering_layers[p]}`).join(", ")}`
      : gen.applied_preferences_text.length
      ? `Prompt: ${gen.applied_preferences_text.join(", ")}`
      : "No preference applied";

    if (!slot) {
      return `
        <div class="extra-method-row">
          <div class="split-col-head">
            <strong style="font-size:14px;color:var(--ink)">${escapeHtml(METHOD_LABELS[methodKey])}</strong>
            <span class="verdict ${vClass}">${vText}</span>
          </div>
          <div class="reply-prose">${markAcronyms(gen.response_text, turn)}</div>
          <div class="reply-foot">
            <span>${escapeHtml(mech)}</span>
            <span>${gen.input_tokens} in &middot; ${wc} words &middot; ${gen.ttft_ms.toFixed(0)} ms</span>
          </div>
        </div>`;
    }

    const pillsHtml = Object.entries(METHOD_LABELS)
      .map(
        ([k, v]) =>
          `<button class="m-pill ${k === methodKey ? "active" : ""}" data-slot="${slot}" data-method="${k}">${v}</button>`
      )
      .join("");

    return `
      <div class="split-col">
        <div class="split-col-head">
          <div class="method-tabs">${pillsHtml}</div>
          <span class="verdict ${vClass}">${vText}</span>
        </div>
        <div class="reply-prose">${markAcronyms(gen.response_text, turn)}</div>
        <div class="reply-foot">
          <span>${escapeHtml(mech)}</span>
          <span>${gen.input_tokens} in &middot; ${wc} words &middot; ${gen.ttft_ms.toFixed(0)} ms</span>
        </div>
      </div>`;
  }

  function renderReplay() {
    const sc = DATA.scenarios[curSid];
    if (!sc || !rScenarioTabs || !rSessions || !rUtterance || !rCompare) return;

    rScenarioTabs.innerHTML = sids
      .map(
        (id) =>
          `<button class="sc-pill ${id === curSid ? "active" : ""}" data-sid="${id}">${escapeHtml(SCENARIO_TITLES[id] || id)}</button>`
      )
      .join("");
    rScenarioTabs.querySelectorAll(".sc-pill").forEach((btn) =>
      btn.addEventListener("click", () => {
        curSid = btn.dataset.sid;
        const nextSc = DATA.scenarios[curSid];
        const firstTask = nextSc.turns.findIndex((t) => t.is_task_turn);
        curTidx = firstTask >= 0 ? firstTask : 0;
        renderReplay();
      })
    );

    rSessions.innerHTML = sc.turns
      .map(
        (t, idx) =>
          `<button class="s-step ${idx === curTidx ? "active" : ""}" data-tidx="${idx}">S${t.session_index} · ${escapeHtml(cleanUser(t.user_id))}</button>`
      )
      .join("");
    rSessions.querySelectorAll(".s-step").forEach((b) =>
      b.addEventListener("click", () => {
        curTidx = Number(b.dataset.tidx);
        renderReplay();
      })
    );

    const turn = sc.turns[curTidx];
    const trace = DATA.traces.find(
      (tr) =>
        tr.scenario_id === curSid &&
        tr.session_index === turn.session_index &&
        tr.method === "baseline"
    );

    const stored = trace && trace.stored_active.length ? trace.stored_active.join(", ") : "empty";
    const resolved = trace && trace.resolved_active.length ? trace.resolved_active.join(", ") : "none";
    const suppressed = trace && trace.suppressed.length ? trace.suppressed.join(", ") : "";

    rUtterance.innerHTML = `
      <div class="chapter-num" style="margin-bottom:4px">Session ${turn.session_index} &bull; ${escapeHtml(cleanUser(turn.user_id))} &bull; ${escapeHtml(turn.task_family.replace("_", " "))}</div>
      <div class="utterance-text">&ldquo;${escapeHtml(turn.utterance)}&rdquo;</div>
      <div class="trace-meta">
        <span>LLM Extractor: <strong>${escapeHtml(trace ? trace.predicted_class : "n/a")}</strong></span>
        <span>Stored Profile: <strong>${escapeHtml(stored)}</strong></span>
        <span>Active This Turn: <strong class="copper">${escapeHtml(resolved)}</strong></span>
        ${suppressed ? `<span>One-Shot Suppressed: <strong class="copper">${escapeHtml(suppressed)}</strong></span>` : ""}
      </div>
    `;

    if (!turn.is_task_turn) {
      rCompare.innerHTML = `<div style="grid-column:1/-1;font-size:15px;color:var(--ink-2);padding:12px 0">
        This session updates the user's memory state only. Select <strong>S${turn.session_index + 1}</strong> above to compare how the model answers in a fresh session with zero conversation history.
      </div>`;
      if (rExtra) rExtra.innerHTML = "";
      return;
    }

    const exId = `${curSid}__s${turn.session_index}`;
    rCompare.innerHTML =
      renderSplitColumn(leftM, exId, turn, "left") +
      renderSplitColumn(rightM, exId, turn, "right");

    rCompare.querySelectorAll(".m-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (btn.dataset.slot === "left") leftM = btn.dataset.method;
        else rightM = btn.dataset.method;
        renderReplay();
      });
    });

    if (rExtra) {
      const rest = Object.keys(METHOD_LABELS).filter((k) => k !== leftM && k !== rightM);
      rExtra.innerHTML = `<div class="extra-methods-stack">
        ${rest.map((k) => renderSplitColumn(k, exId, turn, null)).join("")}
      </div>`;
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
