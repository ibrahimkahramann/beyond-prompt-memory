"""Build a self-contained interactive Three.js + WebGL + Motion demo from real Qwen3-8B results.

Usage:
    python scripts/build_demo.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path


def _strip_esm_export(js_code: str) -> str:
    """Convert top-level `export ` declarations so modules can be cleanly inlined into one `<script type="module">`."""
    return re.sub(r"(?m)^export\s+(?=(?:async\s+)?function\s+|const\s+|let\s+|class\s+)", "", js_code)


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
        "tuning_sweep": results["tuning_sweep"],
        "track1_single_summary": results["track1_single_summary"],
        "track1_multi_summary": results["track1_multi_summary"],
        "track1_negative_summary": results["track1_negative_summary"],
        "track2_e2e_summary": results["track2_e2e_summary"],
        "scenarios": {
            sid: scenarios_by_id[sid] for sid in replays["scenario_ids"] if sid in scenarios_by_id
        },
        "traces": replays["traces"],
        "generations": replays["generations"],
        "evaluations": replays["evaluations"],
    }

    src_dir = Path("demo_src")
    template = (src_dir / "template.html").read_text(encoding="utf-8")
    css = (src_dir / "styles.css").read_text(encoding="utf-8")
    webgl_js = _strip_esm_export((src_dir / "webgl_scene.js").read_text(encoding="utf-8"))
    app_js = _strip_esm_export((src_dir / "app.js").read_text(encoding="utf-8"))

    # Escape </script> defensively inside embedded JSON
    safe_json = json.dumps(demo_payload, ensure_ascii=False).replace("</", "<\\/")

    html = (
        template.replace("/*__INLINE_CSS__*/", css)
        .replace("/*__INLINE_DATA__*/", safe_json)
        .replace("/*__INLINE_WEBGL_JS__*/", webgl_js)
        .replace("/*__INLINE_APP_JS__*/", app_js)
    )

    out = Path("demo/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Built WebGL + Motion interactive demo at {out.resolve()} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
