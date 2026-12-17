"""Build a self-contained interactive HTML demo from real Qwen3-8B Track 2 multi-session replays.

Usage:
    python scripts/build_demo.py
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    results = json.loads(Path("results/results_export.json").read_text(encoding="utf-8"))
    scenarios_raw = []
    with Path("data/test_multisession.jsonl").open("r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                scenarios_raw.append(json.loads(line))
    scenarios_by_id = {s["scenario_id"]: s for s in scenarios_raw}

    replays = results["demo_replays"]
    demo_payload = {
        "model_id": results["steering_config"]["model_id"],
        "steering_config": results["steering_config"],
        "scenarios": {
            sid: scenarios_by_id[sid] for sid in replays["scenario_ids"] if sid in scenarios_by_id
        },
        "traces": replays["traces"],
        "generations": replays["generations"],
        "evaluations": replays["evaluations"],
        "e2e_summary": results["track2_e2e_summary"],
    }

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Beyond Prompt Memory — Interactive Multi-Session Replay Demo</title>
<style>
  :root {{
    --bg: #f8fafc; --card: #ffffff; --border: #e2e8f0; --text: #0f172a;
    --muted: #64748b; --blue: #2563eb; --orange: #ea580c; --teal: #0d9488;
    --green: #16a34a; --red: #dc2626;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: "Segoe UI", system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); }}
  header {{ background: #0f172a; color: #fff; padding: 20px 28px; }}
  header h1 {{ margin: 0 0 6px; font-size: 20px; }}
  header p {{ margin: 0; color: #cbd5e1; font-size: 13.5px; }}
  .container {{ max-width: 1240px; margin: 20px auto; padding: 0 20px 48px; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: center; background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px 18px; margin-bottom: 18px; }}
  .controls label {{ font-weight: 600; font-size: 13px; color: #334155; }}
  select {{ padding: 7px 10px; border-radius: 6px; border: 1px solid #cbd5e1; font-size: 13.5px; background: #fff; }}
  .turn-tabs {{ display: flex; gap: 8px; flex-wrap: wrap; margin-left: auto; }}
  .turn-btn {{ border: 1px solid #cbd5e1; background: #f1f5f9; color: #334155; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 600; }}
  .turn-btn.active {{ background: var(--blue); color: #fff; border-color: var(--blue); }}
  .panel {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px 20px; margin-bottom: 18px; }}
  .meta-row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-top: 10px; }}
  .badge {{ display: inline-block; padding: 3px 9px; border-radius: 999px; font-size: 12px; font-weight: 600; background: #e2e8f0; color: #1e293b; }}
  .badge.ok {{ background: #dcfce7; color: #166534; }}
  .badge.fail {{ background: #fee2e2; color: #991b1b; }}
  .badge.steer {{ background: #ffedd5; color: #9a3412; }}
  .badge.text {{ background: #dbeafe; color: #1e40af; }}
  .badge.warn {{ background: #fef9c3; color: #854d0e; }}
  .utterance {{ font-size: 15px; line-height: 1.5; background: #f1f5f9; padding: 12px 14px; border-radius: 8px; border-left: 4px solid var(--blue); white-space: pre-wrap; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 14px; }}
  .method-card {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; }}
  .method-head {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 8px; }}
  .method-name {{ font-weight: 700; font-size: 14.5px; text-transform: uppercase; letter-spacing: 0.4px; }}
  .response-box {{ font-size: 13px; line-height: 1.5; white-space: pre-wrap; background: #f8fafc; padding: 10px; border-radius: 6px; border: 1px solid #e2e8f0; max-height: 260px; overflow-y: auto; }}
  .telemetry {{ font-size: 12px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 10px; }}
</style>
</head>
<body>
<header>
  <h1>Beyond Prompt Memory — Multi-Session Personalization Replay</h1>
  <p>Real outputs from <strong>Qwen/Qwen3-8B</strong> (bfloat16, NVIDIA L4) comparing 5 methods across persistent preferences, one-shot exceptions, cancellations, and cross-user isolation.</p>
</header>
<div class="container">
  <div class="controls">
    <label for="scenarioSelect">Scenario:</label>
    <select id="scenarioSelect"></select>
    <div class="turn-tabs" id="turnTabs"></div>
  </div>
  <div class="panel" id="turnPanel"></div>
  <div class="grid" id="methodsGrid"></div>
</div>
<script>
const DATA = {json.dumps(demo_payload, ensure_ascii=False)};
const METHODS = ["baseline", "full_profile", "selective_text", "steering", "hybrid"];

const scenarioSelect = document.getElementById("scenarioSelect");
const turnTabs = document.getElementById("turnTabs");
const turnPanel = document.getElementById("turnPanel");
const methodsGrid = document.getElementById("methodsGrid");

let currentScenarioId = Object.keys(DATA.scenarios)[0];
let currentTurnIdx = 0;

for (const [sid, sc] of Object.entries(DATA.scenarios)) {{
  const opt = document.createElement("option");
  opt.value = sid;
  opt.textContent = `${{sid}} — ${{sc.description}}`;
  scenarioSelect.appendChild(opt);
}}

scenarioSelect.addEventListener("change", () => {{
  currentScenarioId = scenarioSelect.value;
  currentTurnIdx = 0;
  render();
}});

function escapeHtml(s) {{
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}}

function render() {{
  const sc = DATA.scenarios[currentScenarioId];
  turnTabs.innerHTML = "";
  sc.turns.forEach((t, idx) => {{
    const btn = document.createElement("button");
    btn.className = "turn-btn" + (idx === currentTurnIdx ? " active" : "");
    btn.textContent = `Session ${{t.session_index}} (${{t.user_id}})`;
    btn.onclick = () => {{ currentTurnIdx = idx; render(); }};
    turnTabs.appendChild(btn);
  }});

  const turn = sc.turns[currentTurnIdx];
  const trace = DATA.traces.find(
    tr => tr.scenario_id === currentScenarioId && tr.session_index === turn.session_index && tr.method === "baseline"
  );

  const expectedCls = turn.expected_persistence_class;
  const predCls = trace ? trace.predicted_class : "n/a";
  const clsOk = expectedCls === predCls;

  turnPanel.innerHTML = `
    <div style="font-size:12.5px;color:#64748b;margin-bottom:6px;">
      <strong>User:</strong> ${{escapeHtml(turn.user_id)}} &nbsp;|&nbsp;
      <strong>Task Family:</strong> ${{escapeHtml(turn.task_family)}} &nbsp;|&nbsp;
      <strong>Turn Type:</strong> ${{turn.is_task_turn ? "Evaluated Task Turn" : "Preference State Update Only"}}
    </div>
    <div class="utterance">${{escapeHtml(turn.utterance)}}</div>
    <div class="meta-row">
      <span class="badge ${{clsOk ? 'ok' : 'fail'}}">Extractor: ${{escapeHtml(predCls)}} (expected: ${{escapeHtml(expectedCls)}})</span>
      <span class="badge">Stored Profile: ${{trace && trace.stored_active.length ? trace.stored_active.join(", ") : "none"}}</span>
      <span class="badge text">Resolved Active: ${{trace && trace.resolved_active.length ? trace.resolved_active.join(", ") : "none"}}</span>
      ${{trace && trace.suppressed.length ? `<span class="badge warn">One-Shot Suppressed: ${{trace.suppressed.join(", ")}}</span>` : ""}}
    </div>
  `;

  methodsGrid.innerHTML = "";
  if (!turn.is_task_turn) {{
    methodsGrid.innerHTML = `<div class="panel" style="grid-column:1/-1;color:#475569;">
      This session only updates or queries user preference state (no task response generated). Advance to the next session tab to inspect how all 5 methods behave with this updated state.
    </div>`;
    return;
  }}

  const exId = `${{currentScenarioId}}__s${{turn.session_index}}`;
  for (const m of METHODS) {{
    const gen = DATA.generations.find(g => g.example_id === exId && g.method === m);
    const ev = DATA.evaluations.find(e => e.example_id === exId && e.method === m);
    if (!gen || !ev) continue;

    const steerInfo = Object.keys(gen.steering_alphas || {{}}).length
      ? Object.entries(gen.steering_alphas).map(([p, a]) => `${{p}}@L${{gen.steering_layers[p]}}(a=${{a}})`).join(", ")
      : "none";

    const card = document.createElement("div");
    card.className = "method-card";
    card.innerHTML = `
      <div class="method-head">
        <span class="method-name">${{m}}</span>
        <span class="badge ${{ev.joint_success ? 'ok' : 'fail'}}">${{ev.joint_success ? 'JOINT PASS' : 'JOINT FAIL'}}</span>
      </div>
      <div class="meta-row" style="margin-top:0;">
        <span class="badge ${{ev.preference_adherence ? 'ok' : 'fail'}}">Pref: ${{ev.preference_adherence ? 'Pass' : 'Fail'}}</span>
        <span class="badge ${{ev.task_correctness ? 'ok' : 'fail'}}">Task: ${{ev.task_correctness ? 'Pass' : 'Fail'}}</span>
        ${{gen.applied_preferences_text.length ? `<span class="badge text">Text: ${{gen.applied_preferences_text.join(", ")}}</span>` : ""}}
        ${{gen.applied_preferences_steered.length ? `<span class="badge steer">Steered: ${{steerInfo}}</span>` : ""}}
      </div>
      <div class="response-box">${{escapeHtml(gen.response_text)}}</div>
      <div class="telemetry">
        <span>In: <strong>${{gen.input_tokens}}</strong> tok</span>
        <span>Out: <strong>${{gen.output_tokens}}</strong> tok</span>
        <span>TTFT: <strong>${{gen.ttft_ms.toFixed(0)}}</strong> ms</span>
        <span>Latency: <strong>${{(gen.total_latency_ms / 1000).toFixed(2)}}</strong> s</span>
      </div>
    `;
    methodsGrid.appendChild(card);
  }}
}}

render();
</script>
</body>
</html>
"""
    out = Path("demo/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Built interactive demo at {out.resolve()} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
