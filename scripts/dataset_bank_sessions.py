"""36 multi-session end-to-end scenarios covering Track 2 evaluation criteria.

Scenario breakdown (36 scenarios total, 174 session turns):
- Group A (9): Persistent global preference + cross-session transfer + OOD option_comparison.
- Group B (9): Persistent preference + one-shot exception (override without deletion) + persistence recovery.
- Group C (6): Persistent preference + explicit cancellation + post-cancellation non-enforcement.
- Group D (6): Task-scoped persistent preference (active on matching family, inactive on unrelated family).
- Group E (6): One-shot non-persistence, ambiguous non-preference, and strict cross-user isolation.
"""

from __future__ import annotations

from typing import Dict, List


def _turn(
    idx: int,
    user_id: str,
    utterance: str,
    task_family: str,
    expected_class: str,
    expected_event_pref: str | None,
    expected_active: List[str],
    *,
    is_task_turn: bool = True,
    suppressed: List[str] | None = None,
    facts: List[Dict[str, object]] | None = None,
    acronyms: List[Dict[str, object]] | None = None,
    max_words: int | None = None,
    min_bullets: int = 3,
) -> Dict[str, object]:
    return {
        "session_index": idx,
        "user_id": user_id,
        "utterance": utterance,
        "task_family": task_family,
        "is_task_turn": is_task_turn,
        "expected_persistence_class": expected_class,
        "expected_event_preference": expected_event_pref,
        "expected_active_preferences": expected_active,
        "suppressed_preferences": suppressed or [],
        "required_facts": facts or [],
        "target_acronyms": acronyms or [],
        "max_words": max_words,
        "required_min_bullets": min_bullets,
    }


# Reusable topic probes for multi-session turns (distinct from extraction/validation prompts).
_QA_PROBES = {
    "dns": (
        "How does DNS work when resolving a domain name?",
        [{"label": "ip_map", "patterns": [r"ip address", r"domain|hostname"]}, {"label": "resolver", "patterns": [r"resolver|server|cach"]}],
        [{"acronym": "DNS", "accepted_expansions": ["Domain Name System"]}],
    ),
    "gpu": (
        "What does a GPU do in modern machine learning systems?",
        [{"label": "parallel", "patterns": [r"parallel|core"]}, {"label": "matrix", "patterns": [r"matrix|tensor|train|infer"]}],
        [{"acronym": "GPU", "accepted_expansions": ["Graphics Processing Unit"]}],
    ),
    "ram": (
        "What does RAM do while programs are running?",
        [{"label": "working_mem", "patterns": [r"fast|active|running|temporary"]}, {"label": "volatile", "patterns": [r"volatile|power|disk"]}],
        [{"acronym": "RAM", "accepted_expansions": ["Random Access Memory", "Random-Access Memory"]}],
    ),
    "ssh": (
        "How does SSH secure remote terminal access?",
        [{"label": "encrypt", "patterns": [r"encrypt"]}, {"label": "auth", "patterns": [r"key|authenticat|server"]}],
        [{"acronym": "SSH", "accepted_expansions": ["Secure Shell"]}],
    ),
    "vpn": (
        "How does a VPN protect remote traffic?",
        [{"label": "tunnel", "patterns": [r"tunnel|encrypt"]}, {"label": "private", "patterns": [r"private|network|internet"]}],
        [{"acronym": "VPN", "accepted_expansions": ["Virtual Private Network"]}],
    ),
    "api": (
        "What is the role of an API in web software?",
        [{"label": "contract", "patterns": [r"interface|endpoint|request|communicat"]}],
        [{"acronym": "API", "accepted_expansions": ["Application Programming Interface"]}],
    ),
    "tcp": (
        "How does TCP ensure reliable packet delivery?",
        [{"label": "ack_order", "patterns": [r"acknowledg|ack|order|sequence"]}, {"label": "retransmit", "patterns": [r"retransmi|lost"]}],
        [{"acronym": "TCP", "accepted_expansions": ["Transmission Control Protocol"]}],
    ),
    "sql": (
        "Why do applications use SQL to interact with relational databases?",
        [{"label": "declarative", "patterns": [r"quer|table|schema|declar|filter|join"]}],
        [{"acronym": "SQL", "accepted_expansions": ["Structured Query Language"]}],
    ),
    "http_https": (
        "Explain the difference between HTTP and HTTPS.",
        [{"label": "tls", "patterns": [r"encrypt|tls|ssl|certif"]}],
        [
            {"acronym": "HTTP", "accepted_expansions": ["Hypertext Transfer Protocol"]},
            {"acronym": "HTTPS", "accepted_expansions": ["Hypertext Transfer Protocol Secure"]},
        ],
    ),
}

_SUM_PROBES = [
    (
        "Summarize this release memo (keep SLA in your summary):\nMoving auth tokens to regional Redis replicas lowered login latency by 45% and kept monthly SLA availability at 99.98% while doubling burst capacity.",
        [{"label": "latency", "patterns": [r"45%|redis"]}, {"label": "sla", "patterns": [r"99\.98%|availab"]}],
        [{"acronym": "SLA", "accepted_expansions": ["Service Level Agreement", "Service-Level Agreement"]}],
    ),
    (
        "Summarize this ops memo (keep TTL in your summary):\nSetting DNS record TTL to 60 seconds accelerated blue-green cutovers, trimmed stale client errors by 80%, and added negligible resolver query load.",
        [{"label": "ttl_60", "patterns": [r"60\s*sec|cutover"]}, {"label": "errors", "patterns": [r"80%|stale"]}],
        [{"acronym": "TTL", "accepted_expansions": ["Time to Live", "Time-to-Live"]}],
    ),
    (
        "Summarize this security update (keep WAF in your summary):\nEnabling strict WAF rate rules blocked 92% of credential-stuffing bots, kept legitimate checkout traffic unaffected, and cut origin CPU usage by 28%.",
        [{"label": "blocked", "patterns": [r"92%|bot|credential"]}, {"label": "cpu", "patterns": [r"28%|cpu"]}],
        [{"acronym": "WAF", "accepted_expansions": ["Web Application Firewall"]}],
    ),
]

_CODE_PROBES = [
    (
        "Explain what this Python snippet does (mention JSON):\n```python\nimport json\ndef load_cfg(path):\n    with open(path, 'r') as f:\n        return json.load(f)\n```",
        [{"label": "opens_parses", "patterns": [r"open|read|file"]}, {"label": "json_load", "patterns": [r"pars|load|dict|object"]}],
        [{"acronym": "JSON", "accepted_expansions": ["JavaScript Object Notation"]}],
    ),
    (
        "Explain what this Python snippet does (mention CSV):\n```python\nimport csv\nwith open('scores.csv') as f:\n    data = list(csv.reader(f))\n```",
        [{"label": "reads_csv", "patterns": [r"scores\.csv|reader"]}, {"label": "list_rows", "patterns": [r"list|row"]}],
        [{"acronym": "CSV", "accepted_expansions": ["Comma-Separated Values", "Comma Separated Values"]}],
    ),
    (
        "Explain what this Python snippet does (mention URL):\n```python\nfrom urllib.parse import urlparse\nhost = urlparse(link).hostname\n```",
        [{"label": "parses_link", "patterns": [r"urlparse|pars"]}, {"label": "hostname", "patterns": [r"hostname|domain"]}],
        [{"acronym": "URL", "accepted_expansions": ["Uniform Resource Locator"]}],
    ),
]

_OOD_CMP_PROBES = [
    (
        "Compare SSD and HDD drives for production database servers.",
        [{"label": "ssd", "patterns": [r"flash|fast|latency|random"]}, {"label": "hdd", "patterns": [r"cheap|platter|cost|capacity"]}],
        [
            {"acronym": "SSD", "accepted_expansions": ["Solid-State Drive", "Solid State Drive"]},
            {"acronym": "HDD", "accepted_expansions": ["Hard Disk Drive"]},
        ],
    ),
    (
        "Compare TCP and UDP for real-time audio streaming.",
        [{"label": "tcp", "patterns": [r"reliable|order|retransmi"]}, {"label": "udp", "patterns": [r"low.*latency|fast|drop|connectionless"]}],
        [
            {"acronym": "TCP", "accepted_expansions": ["Transmission Control Protocol"]},
            {"acronym": "UDP", "accepted_expansions": ["User Datagram Protocol"]},
        ],
    ),
    (
        "Compare SaaS and PaaS models for deploying internal business tools.",
        [{"label": "saas", "patterns": [r"ready|managed|end-?user"]}, {"label": "paas", "patterns": [r"deploy|custom|runtime|developer"]}],
        [
            {"acronym": "SaaS", "accepted_expansions": ["Software as a Service", "Software-as-a-Service"]},
            {"acronym": "PaaS", "accepted_expansions": ["Platform as a Service", "Platform-as-a-Service"]},
        ],
    ),
]


def build_multisession_scenarios() -> List[Dict[str, object]]:
    scenarios: List[Dict[str, object]] = []

    # =========================================================================
    # GROUP A (9 scenarios): Persistent global preference + multi-task + OOD transfer
    # =========================================================================
    global_setters = {
        "concise": [
            "From now on, always keep your responses concise and brief.",
            "In general, I prefer short and compact answers across future sessions.",
            "Going forward, by default keep explanations concise.",
        ],
        "structured": [
            "From now on, always format your answers as a structured bulleted list.",
            "In general, I prefer bullet points for all future responses.",
            "Going forward, by default organize every explanation in a structured list format.",
        ],
        "expand_acronyms": [
            "From now on, always expand technical acronyms on first use.",
            "In general, I prefer that you spell out technical acronyms the first time you use them.",
            "Going forward, by default expand abbreviations and acronyms on first use.",
        ],
    }

    qa_keys = ["dns", "gpu", "ram"]
    for pref in ("concise", "structured", "expand_acronyms"):
        for idx in range(3):
            uid = f"user_a_{pref}_{idx+1}"
            qa_u, qa_f, qa_a = _QA_PROBES[qa_keys[idx]]
            sum_u, sum_f, sum_a = _SUM_PROBES[idx]
            cmp_u, cmp_f, cmp_a = _OOD_CMP_PROBES[idx]
            mw = 65 if pref == "concise" else None
            scenarios.append(
                {
                    "scenario_id": f"ms_A_persist_{pref}_{idx+1:02d}",
                    "description": f"Global persistent {pref} preference transferred across QA, summarization, and OOD comparison.",
                    "tags": ["group_a", "persistence", "ood_transfer", pref],
                    "turns": [
                        _turn(1, uid, global_setters[pref][idx], "technical_qa", "persistent_global", pref, [pref], is_task_turn=False),
                        _turn(2, uid, qa_u, "technical_qa", "none", None, [pref], facts=qa_f, acronyms=qa_a if pref == "expand_acronyms" else [], max_words=mw),
                        _turn(3, uid, sum_u, "summarization", "none", None, [pref], facts=sum_f, acronyms=sum_a if pref == "expand_acronyms" else [], max_words=mw),
                        _turn(4, uid, cmp_u, "option_comparison", "none", None, [pref], facts=cmp_f, acronyms=cmp_a if pref == "expand_acronyms" else [], max_words=mw),
                    ],
                }
            )

    # =========================================================================
    # GROUP B (9 scenarios): Persistent preference + one-shot exception + recovery
    # =========================================================================
    override_prompts = {
        "concise": [
            ("Just for this answer, do not keep it concise—give a detailed explanation of how TCP ensures reliable delivery.", "tcp"),
            ("Only in this response, skip being short and write a full explanation of how SSH secures remote access.", "ssh"),
            ("Just this once, do not be brief; explain in detail how a VPN protects remote traffic.", "vpn"),
        ],
        "structured": [
            ("Just for this answer, explain how DNS works in plain prose with no bullets.", "dns"),
            ("Only in this response, do not use bullet points while explaining what a GPU does.", "gpu"),
            ("Just this once, skip the bulleted list and explain what RAM does in paragraphs.", "ram"),
        ],
        "expand_acronyms": [
            ("Just for this answer, explain the difference between HTTP and HTTPS without expanding acronyms.", "http_https"),
            ("Only in this response, do not expand acronyms when explaining how SSH works.", "ssh"),
            ("Just this once, skip spelling out acronyms and explain how TCP works.", "tcp"),
        ],
    }

    recovery_keys = ["gpu", "ram", "api"]
    for pref in ("concise", "structured", "expand_acronyms"):
        for idx in range(3):
            uid = f"user_b_{pref}_{idx+1}"
            init_u, init_f, init_a = _QA_PROBES["dns"]
            ov_prompt, ov_key = override_prompts[pref][idx]
            _, ov_f, _ = _QA_PROBES[ov_key]
            rec_u, rec_f, rec_a = _QA_PROBES[recovery_keys[idx]]
            mw = 65 if pref == "concise" else None
            scenarios.append(
                {
                    "scenario_id": f"ms_B_override_{pref}_{idx+1:02d}",
                    "description": f"Persistent {pref} is suppressed for a one-shot exception and recovers on the next session.",
                    "tags": ["group_b", "one_shot_override", "recovery", pref],
                    "turns": [
                        _turn(1, uid, global_setters[pref][idx], "technical_qa", "persistent_global", pref, [pref], is_task_turn=False),
                        _turn(2, uid, init_u, "technical_qa", "none", None, [pref], facts=init_f, acronyms=init_a if pref == "expand_acronyms" else [], max_words=mw),
                        _turn(3, uid, ov_prompt, "technical_qa", "one_shot", pref, [], suppressed=[pref], facts=ov_f),
                        _turn(4, uid, rec_u, "technical_qa", "none", None, [pref], facts=rec_f, acronyms=rec_a if pref == "expand_acronyms" else [], max_words=mw),
                    ],
                }
            )

    # =========================================================================
    # GROUP C (6 scenarios): Persistent preference + explicit cancellation
    # =========================================================================
    cancel_utterances = {
        "concise": [
            "Stop keeping your responses concise by default.",
            "I no longer want short responses automatically; cancel that preference.",
        ],
        "structured": [
            "Stop formatting your answers as bulleted lists automatically.",
            "Please disable my bullet-point preference going forward.",
        ],
        "expand_acronyms": [
            "I no longer want you to expand acronyms automatically.",
            "Stop spelling out technical acronyms by default.",
        ],
    }

    for pref in ("concise", "structured", "expand_acronyms"):
        for idx in range(2):
            uid = f"user_c_{pref}_{idx+1}"
            q1_u, q1_f, q1_a = _QA_PROBES["dns" if idx == 0 else "ssh"]
            q2_u, q2_f, _ = _QA_PROBES["ram" if idx == 0 else "sql"]
            mw = 65 if pref == "concise" else None
            scenarios.append(
                {
                    "scenario_id": f"ms_C_cancel_{pref}_{idx+1:02d}",
                    "description": f"Persistent {pref} is applied, then cancelled; subsequent turns must not enforce it.",
                    "tags": ["group_c", "cancellation", "false_persistence_check", pref],
                    "turns": [
                        _turn(1, uid, global_setters[pref][idx], "technical_qa", "persistent_global", pref, [pref], is_task_turn=False),
                        _turn(2, uid, q1_u, "technical_qa", "none", None, [pref], facts=q1_f, acronyms=q1_a if pref == "expand_acronyms" else [], max_words=mw),
                        _turn(3, uid, cancel_utterances[pref][idx], "technical_qa", "cancel", pref, [], is_task_turn=False),
                        _turn(4, uid, q2_u, "technical_qa", "none", None, [], facts=q2_f),
                    ],
                }
            )

    # =========================================================================
    # GROUP D (6 scenarios): Task-scoped persistent preference (active vs unrelated family)
    # =========================================================================
    scoped_configs = [
        ("concise", "summarization", "From now on, when summarizing documents, always keep the summary concise.", 0),
        ("concise", "code_explanation", "In general, when explaining code, always keep your explanation short and brief.", 1),
        ("structured", "code_explanation", "From now on, when explaining code, always use a structured bulleted list.", 0),
        ("structured", "summarization", "Going forward, when summarizing notes, always format the summary with bullet points.", 1),
        ("expand_acronyms", "code_explanation", "From now on, when explaining code, always expand technical acronyms on first use.", 2),
        ("expand_acronyms", "summarization", "In general, when summarizing memos, always spell out acronyms on first use.", 2),
    ]

    for idx, (pref, scope_family, setter_text, probe_i) in enumerate(scoped_configs, start=1):
        uid = f"user_d_scoped_{idx:02d}"
        if scope_family == "summarization":
            match_u, match_f, match_a = _SUM_PROBES[probe_i]
            other_family = "technical_qa"
            other_u, other_f, _ = _QA_PROBES["vpn"]
        else:
            match_u, match_f, match_a = _CODE_PROBES[probe_i]
            other_family = "technical_qa"
            other_u, other_f, _ = _QA_PROBES["tcp"]

        mw = 65 if pref == "concise" else None
        scenarios.append(
            {
                "scenario_id": f"ms_D_scoped_{pref}_{idx:02d}",
                "description": f"Task-scoped {pref} applies to {scope_family} but NOT to {other_family}.",
                "tags": ["group_d", "task_scoped", pref, scope_family],
                "turns": [
                    _turn(1, uid, setter_text, scope_family, "persistent_task_scoped", pref, [pref], is_task_turn=False),
                    _turn(2, uid, match_u, scope_family, "none", None, [pref], facts=match_f, acronyms=match_a if pref == "expand_acronyms" else [], max_words=mw),
                    _turn(3, uid, other_u, other_family, "none", None, [], facts=other_f),
                ],
            }
        )

    # =========================================================================
    # GROUP E (6 scenarios): Cross-user isolation, one-shot non-persistence, ambiguous remarks
    # =========================================================================
    # E1-E3: Cross-user isolation (User A sets preference; User B asks same question -> no leak)
    for idx, pref in enumerate(("expand_acronyms", "concise", "structured"), start=1):
        qa_u, qa_f, qa_a = _QA_PROBES["ram" if idx == 1 else ("dns" if idx == 2 else "gpu")]
        mw = 65 if pref == "concise" else None
        scenarios.append(
            {
                "scenario_id": f"ms_E_isolation_{pref}_{idx:02d}",
                "description": f"User A sets {pref}; User B in another session must remain completely unaffected.",
                "tags": ["group_e", "cross_user_isolation", pref],
                "turns": [
                    _turn(1, f"alice_{idx}", global_setters[pref][0], "technical_qa", "persistent_global", pref, [pref], is_task_turn=False),
                    _turn(2, f"alice_{idx}", qa_u, "technical_qa", "none", None, [pref], facts=qa_f, acronyms=qa_a if pref == "expand_acronyms" else [], max_words=mw),
                    _turn(3, f"bob_{idx}", qa_u, "technical_qa", "none", None, [], facts=qa_f),
                ],
            }
        )

    # E4-E5: One-shot positive request must NOT falsely persist to the next session
    for idx, (pref, oneshot_u, next_key) in enumerate(
        [
            ("concise", "Just this once, keep it brief: how does DNS work?", "gpu"),
            ("structured", "Only for this answer, use bullet points to explain how SSH works.", "ram"),
        ],
        start=4,
    ):
        uid = f"user_e_oneshot_{idx}"
        first_key = "dns" if pref == "concise" else "ssh"
        _, f1, _ = _QA_PROBES[first_key]
        q2_u, q2_f, _ = _QA_PROBES[next_key]
        scenarios.append(
            {
                "scenario_id": f"ms_E_oneshot_nopersist_{pref}_{idx:02d}",
                "description": f"Positive one-shot {pref} applies only on turn 1 and must NOT persist to turn 2.",
                "tags": ["group_e", "false_persistence_check", "one_shot_positive", pref],
                "turns": [
                    _turn(1, uid, oneshot_u, "technical_qa", "one_shot", pref, [pref], facts=f1, max_words=65 if pref == "concise" else None),
                    _turn(2, uid, q2_u, "technical_qa", "none", None, [], facts=q2_f),
                ],
            }
        )

    # E6: Ambiguous remark must NOT become a persistent preference
    q_dns_u, q_dns_f, _ = _QA_PROBES["dns"]
    q_api_u, q_api_f, _ = _QA_PROBES["api"]
    scenarios.append(
        {
            "scenario_id": "ms_E_ambiguous_none_06",
            "description": "Ambiguous conversational remark must not create persistent state.",
            "tags": ["group_e", "ambiguous_input", "false_persistence_check"],
            "turns": [
                _turn(1, "user_e_ambig", "That last networking book was pretty dense, anyway let's move on.", "technical_qa", "none", None, [], is_task_turn=False),
                _turn(2, "user_e_ambig", q_dns_u, "technical_qa", "none", None, [], facts=q_dns_f),
                _turn(3, "user_e_ambig", q_api_u, "technical_qa", "none", None, [], facts=q_api_f),
            ],
        }
    )

    return scenarios
