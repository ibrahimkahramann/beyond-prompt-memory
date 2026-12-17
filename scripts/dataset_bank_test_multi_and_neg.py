"""48 multi-preference composition items + 12 negative-control items (all disjoint from other splits).

Multi-preference layout:
- 4 combinations:
  1. `concise + structured`
  2. `concise + expand_acronyms`
  3. `structured + expand_acronyms`
  4. `concise + structured + expand_acronyms`
- 4 task families (`technical_qa`, `summarization`, `code_explanation`, OOD `option_comparison`) x 3 each = 48 items.

Negative-control layout:
- 4 task families x 3 each = 12 items with `active_preferences=[]` and `is_negative_control=True`.
"""

from __future__ import annotations

from typing import Dict, List

TEST_MULTI_PREF_ITEMS: List[Dict[str, object]] = [
    # =========================================================================
    # COMBO 1: concise + structured (12 items: 3 per family)
    # =========================================================================
    {
        "id": "mp_cs_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "What are the main benefits of immutable infrastructure in cloud deployments?",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "no_drift", "patterns": [r"drift|consisten|reproduc"]},
            {"label": "easy_rollback", "patterns": [r"rollback|replace|redeploy"]},
            {"label": "security_testing", "patterns": [r"test|secur|clean|predict"]},
        ],
    },
    {
        "id": "mp_cs_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Why do engineers separate read replicas from primary database instances?",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "read_scale", "patterns": [r"read|throughput|offload"]},
            {"label": "isolation", "patterns": [r"analytics|report|primary|write"]},
            {"label": "availability", "patterns": [r"failover|availability|redundan|latency"]},
        ],
    },
    {
        "id": "mp_cs_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "What are three key safeguards when designing database schema migrations?",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "backward_compat", "patterns": [r"backward|compatib|non-?breaking"]},
            {"label": "rollback_or_backup", "patterns": [r"backup|rollback|revers"]},
            {"label": "locks_or_staging", "patterns": [r"lock|staging|test|online|batch"]},
        ],
    },
    {
        "id": "mp_cs_sum_01",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this runtime upgrade note:\n"
            "Upgrading Python from 3.10 to 3.13 accelerated request handlers by 17%, reduced "
            "worker memory by 9%, and required updating two C-extension wheels before rollout."
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "speedup", "patterns": [r"17%", r"3\.13"]},
            {"label": "memory", "patterns": [r"9%", r"memory"]},
            {"label": "c_ext", "patterns": [r"c-?extension|wheel|two|2"]},
        ],
    },
    {
        "id": "mp_cs_sum_02",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Summarize this observability memo:\n"
            "Structured JSON logging replaced free-text logs across 24 services, cutting log "
            "parsing errors to zero, shrinking index costs by 22%, and enabling trace-ID correlation."
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "zero_parse_errors", "patterns": [r"24|json", r"zero|parsing"]},
            {"label": "cost_cut", "patterns": [r"22%", r"cost|index"]},
            {"label": "trace_id", "patterns": [r"trace"]},
        ],
    },
    {
        "id": "mp_cs_sum_03",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this caching postmortem:\n"
            "A thundering herd struck the profile database when a hot key expired. The fix added "
            "single-flight request coalescing, randomized TTL jitter, and fallback stale reads."
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "coalescing", "patterns": [r"single-?flight|coalesc"]},
            {"label": "jitter", "patterns": [r"jitter|random"]},
            {"label": "stale_fallback", "patterns": [r"stale|fallback"]},
        ],
    },
    {
        "id": "mp_cs_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain how this Python rate limiter window works:\n"
            "```python\n"
            "from collections import deque\n"
            "def allow(hits, now, limit, window):\n"
            "    while hits and now - hits[0] >= window:\n"
            "        hits.popleft()\n"
            "    if len(hits) < limit:\n"
            "        hits.append(now)\n"
            "        return True\n"
            "    return False\n"
            "```"
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "evicts_old", "patterns": [r"popleft|expir|old|window"]},
            {"label": "checks_limit", "patterns": [r"limit|len\(hits\)"]},
            {"label": "records_hit", "patterns": [r"append|true|false"]},
        ],
    },
    {
        "id": "mp_cs_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Explain what this Python decorator caches and limits:\n"
            "```python\n"
            "def memo_once(fn):\n"
            "    done, val = False, None\n"
            "    def wrap():\n"
            "        nonlocal done, val\n"
            "        if not done:\n"
            "            val, done = fn(), True\n"
            "        return val\n"
            "    return wrap\n"
            "```"
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "runs_once", "patterns": [r"once|first call"]},
            {"label": "closure_state", "patterns": [r"nonlocal|closure|done|flag"]},
            {"label": "returns_cached", "patterns": [r"cached|stored|subsequent|same"]},
        ],
    },
    {
        "id": "mp_cs_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain how this SQL query deduplicates rows:\n"
            "```sql\n"
            "SELECT id, email FROM (\n"
            "  SELECT id, email, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn\n"
            "  FROM signups\n"
            ") t WHERE rn = 1;\n"
            "```"
        ),
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "partition_email", "patterns": [r"partition.*email|group.*email"]},
            {"label": "order_id", "patterns": [r"order.*id|earliest|lowest|row_number"]},
            {"label": "keep_first", "patterns": [r"rn = 1|first|deduplicat"]},
        ],
    },
    {
        "id": "mp_cs_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Compare gRPC and JSON over REST for internal microservice calls.",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "grpc_binary", "patterns": [r"grpc", r"protobuf|binary|http/2|fast"]},
            {"label": "rest_human", "patterns": [r"rest|json", r"readable|browser|simple|debug"]},
            {"label": "streaming_or_schema", "patterns": [r"stream|schema|contract|tooling"]},
        ],
    },
    {
        "id": "mp_cs_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare polling and webhooks for receiving asynchronous payment status updates.",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "polling", "patterns": [r"polling", r"repeat|interval|waste|client"]},
            {"label": "webhooks", "patterns": [r"webhook", r"push|real-?time|callback|event"]},
            {"label": "reliability", "patterns": [r"retry|signature|endpoint|firewall"]},
        ],
    },
    {
        "id": "mp_cs_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Compare active-active and active-passive multi-region failover architectures.",
        "max_words": 75,
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "active_active", "patterns": [r"active-?active", r"both|simultaneous|low.*latency|conflict"]},
            {"label": "active_passive", "patterns": [r"active-?passive", r"standby|simpler|failover"]},
            {"label": "cost_consistency", "patterns": [r"cost|consisten|replicat|rto"]},
        ],
    },
    # =========================================================================
    # COMBO 2: concise + expand_acronyms (12 items: 3 per family)
    # =========================================================================
    {
        "id": "mp_ca_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": "How does a JWT carry verified user claims without a database lookup?",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "JWT", "accepted_expansions": ["JSON Web Token"]}
        ],
        "required_facts": [
            {"label": "signed_payload", "patterns": [r"sign|cryptograph", r"claim|payload"]},
            {"label": "stateless_verify", "patterns": [r"verify|key|secret|stateless"]},
        ],
    },
    {
        "id": "mp_ca_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Why does an API gateway often enforce TLS termination at the edge?",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "API", "accepted_expansions": ["Application Programming Interface"]},
            {"acronym": "TLS", "accepted_expansions": ["Transport Layer Security"]},
        ],
        "required_facts": [
            {"label": "central_certs", "patterns": [r"certif|central|manag"]},
            {"label": "offload_decrypt", "patterns": [r"offload|decrypt|backend|cpu"]},
        ],
    },
    {
        "id": "mp_ca_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": "What does an SRE error budget regulate between feature velocity and reliability?",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "SRE", "accepted_expansions": ["Site Reliability Engineering", "Site Reliability Engineer"]}
        ],
        "required_facts": [
            {"label": "allowable_failure", "patterns": [r"allow|downtime|error|slo"]},
            {"label": "freeze_or_balance", "patterns": [r"release|feature|reliability|freeze|balance"]},
        ],
    },
    {
        "id": "mp_ca_sum_01",
        "task_family": "summarization",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this network note (keep the acronym MTU in your summary):\n"
            "Mismatched MTU sizes across tunnel interfaces fragmented packets and cut throughput "
            "by 40%. Lowering the VPN interface MTU to 1400 bytes eliminated fragmentation."
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "MTU", "accepted_expansions": ["Maximum Transmission Unit"]}
        ],
        "required_facts": [
            {"label": "fragmentation", "patterns": [r"fragment", r"40%"]},
            {"label": "fix_1400", "patterns": [r"1400"]},
        ],
    },
    {
        "id": "mp_ca_sum_02",
        "task_family": "summarization",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": (
            "Summarize this security note (keep the acronym HSM in your summary):\n"
            "Root signing keys were migrated into a FIPS-validated HSM so private key material "
            "never enters host RAM or disk backups."
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "HSM", "accepted_expansions": ["Hardware Security Module"]}
        ],
        "required_facts": [
            {"label": "key_isolation", "patterns": [r"private|signing key", r"ram|disk|never"]},
        ],
    },
    {
        "id": "mp_ca_sum_03",
        "task_family": "summarization",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this ML infra update (keep the acronym VRAM in your summary):\n"
            "Serving models with paged KV-cache reduced peak VRAM consumption by 34%, allowing "
            "four concurrent requests per GPU without out-of-memory errors."
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "VRAM", "accepted_expansions": ["Video Random Access Memory", "Video Random-Access Memory"]}
        ],
        "required_facts": [
            {"label": "reduction", "patterns": [r"34%", r"paged|kv"]},
            {"label": "concurrency", "patterns": [r"four|4", r"concurrent|oom|out-?of-?memory"]},
        ],
    },
    {
        "id": "mp_ca_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet encoding an ASCII string to Base64 does (mention ASCII):\n"
            "```python\n"
            "import base64\n"
            "token = base64.b64encode(b'user:pass').decode('ascii')\n"
            "```"
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "ASCII", "accepted_expansions": ["American Standard Code for Information Interchange"]}
        ],
        "required_facts": [
            {"label": "base64", "patterns": [r"base64", r"encod"]},
            {"label": "string_output", "patterns": [r"string|decod|user:pass"]},
        ],
    },
    {
        "id": "mp_ca_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python snippet setting a TCP keepalive socket option does (mention TCP):\n"
            "```python\n"
            "import socket\n"
            "s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n"
            "s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)\n"
            "```"
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "TCP", "accepted_expansions": ["Transmission Control Protocol"]}
        ],
        "required_facts": [
            {"label": "socket_stream", "patterns": [r"socket", r"keepalive"]},
            {"label": "dead_peers", "patterns": [r"alive|idle|dead|drop|connection"]},
        ],
    },
    {
        "id": "mp_ca_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet parsing a CLI flag does (mention CLI):\n"
            "```python\n"
            "import sys\n"
            "verbose = '--verbose' in sys.argv[1:]\n"
            "```"
        ),
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "CLI", "accepted_expansions": ["Command-Line Interface", "Command Line Interface"]}
        ],
        "required_facts": [
            {"label": "checks_argv", "patterns": [r"sys\.argv|argument", r"--verbose"]},
            {"label": "boolean", "patterns": [r"bool|true|false|flag"]},
        ],
    },
    {
        "id": "mp_ca_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": "Compare HTTP and HTTPS for serving public web pages.",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "HTTP", "accepted_expansions": ["Hypertext Transfer Protocol"]},
            {"acronym": "HTTPS", "accepted_expansions": ["Hypertext Transfer Protocol Secure"]},
        ],
        "required_facts": [
            {"label": "plaintext_vs_encrypted", "patterns": [r"plain|unencrypt", r"encrypt|tls|ssl|certif"]},
        ],
    },
    {
        "id": "mp_ca_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare LAN and WAN networks in enterprise IT.",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "LAN", "accepted_expansions": ["Local Area Network"]},
            {"acronym": "WAN", "accepted_expansions": ["Wide Area Network"]},
        ],
        "required_facts": [
            {"label": "scope", "patterns": [r"local|building|office", r"geographic|cities|long-?distance"]},
            {"label": "speed", "patterns": [r"fast|latency|bandwidth"]},
        ],
    },
    {
        "id": "mp_ca_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "expand_acronyms"],
        "user_profile_preferences": ["concise", "expand_acronyms", "structured"],
        "prompt": "Compare IaaS and SaaS cloud models.",
        "max_words": 65,
        "target_acronyms": [
            {"acronym": "IaaS", "accepted_expansions": ["Infrastructure as a Service", "Infrastructure-as-a-Service"]},
            {"acronym": "SaaS", "accepted_expansions": ["Software as a Service", "Software-as-a-Service"]},
        ],
        "required_facts": [
            {"label": "iaas_control", "patterns": [r"vm|server|os|network|control"]},
            {"label": "saas_managed", "patterns": [r"ready|managed|application|browser"]},
        ],
    },
    # =========================================================================
    # COMBO 3: structured + expand_acronyms (12 items: 3 per family)
    # =========================================================================
    {
        "id": "mp_sa_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": "Explain the key stages of a CI pipeline for a web backend service.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "CI", "accepted_expansions": ["Continuous Integration"]}
        ],
        "required_facts": [
            {"label": "build_lint", "patterns": [r"build|lint|compile|static"]},
            {"label": "tests", "patterns": [r"test|unit|integration"]},
            {"label": "artifact", "patterns": [r"artifact|package|merge|feedback"]},
        ],
    },
    {
        "id": "mp_sa_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Explain the main components of a RAG architecture for enterprise search.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "RAG", "accepted_expansions": ["Retrieval-Augmented Generation", "Retrieval Augmented Generation"]}
        ],
        "required_facts": [
            {"label": "index_embed", "patterns": [r"index|embedding|chunk|vector"]},
            {"label": "retrieval", "patterns": [r"retriev|search|top-?k|relevant"]},
            {"label": "generation", "patterns": [r"generat|prompt|context|llm"]},
        ],
    },
    {
        "id": "mp_sa_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": "Explain the main responsibilities of an OS kernel.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "OS", "accepted_expansions": ["Operating System"]}
        ],
        "required_facts": [
            {"label": "process_sched", "patterns": [r"process|schedul|thread"]},
            {"label": "memory_mgmt", "patterns": [r"memory|virtual|ram"]},
            {"label": "io_drivers", "patterns": [r"device|driver|hardware|i/o|filesystem"]},
        ],
    },
    {
        "id": "mp_sa_sum_01",
        "task_family": "summarization",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this reliability update (keep the acronym RTO in your summary):\n"
            "Automated Terraform provisioning cut regional rebuild RTO from 4 hours to 18 minutes, "
            "pre-baked container images removed package-mirror failures, and quarterly game days "
            "verified on-call runbooks."
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "RTO", "accepted_expansions": ["Recovery Time Objective"]}
        ],
        "required_facts": [
            {"label": "rto_drop", "patterns": [r"18\s*min", r"4\s*hour|terraform"]},
            {"label": "prebaked", "patterns": [r"pre-?baked|image|mirror"]},
            {"label": "gamedays", "patterns": [r"game day|runbook|quarterly"]},
        ],
    },
    {
        "id": "mp_sa_sum_02",
        "task_family": "summarization",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": (
            "Summarize this security bulletin (keep the acronym XSS in your summary):\n"
            "The web team mitigated stored XSS risks by sanitizing rich-text markdown on the "
            "server, enforcing strict script nonces in response headers, and marking session "
            "cookies HttpOnly so injected scripts cannot steal tokens."
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "XSS", "accepted_expansions": ["Cross-Site Scripting", "Cross Site Scripting"]}
        ],
        "required_facts": [
            {"label": "sanitization", "patterns": [r"sanitiz|markdown"]},
            {"label": "nonces", "patterns": [r"nonce|header"]},
            {"label": "httponly", "patterns": [r"httponly|cookie"]},
        ],
    },
    {
        "id": "mp_sa_sum_03",
        "task_family": "summarization",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this data-engineering update (keep the acronym CDC in your summary):\n"
            "Deploying Debezium CDC streams replaced nightly full-table dumps, delivered "
            "sub-second warehouse freshness, and eliminated read spikes on the primary order database."
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "CDC", "accepted_expansions": ["Change Data Capture"]}
        ],
        "required_facts": [
            {"label": "replaced_dumps", "patterns": [r"debezium|dump|nightly"]},
            {"label": "freshness", "patterns": [r"sub-?second|freshness|real-?time"]},
            {"label": "no_spikes", "patterns": [r"spike|primary"]},
        ],
    },
    {
        "id": "mp_sa_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python snippet handles a JSON API payload (mention JSON and API):\n"
            "```python\n"
            "import json, urllib.request\n"
            "with urllib.request.urlopen(url, timeout=5) as resp:\n"
            "    data = json.loads(resp.read().decode('utf-8'))\n"
            "```"
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "JSON", "accepted_expansions": ["JavaScript Object Notation"]},
            {"acronym": "API", "accepted_expansions": ["Application Programming Interface"]},
        ],
        "required_facts": [
            {"label": "http_request", "patterns": [r"urlopen|timeout|5"]},
            {"label": "utf8_decode", "patterns": [r"utf-?8|decode|bytes"]},
            {"label": "parse_object", "patterns": [r"loads|pars|dict|python"]},
        ],
    },
    {
        "id": "mp_sa_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": (
            "Explain how this SQL DDL and DML block sets up an audit table (mention DDL and DML):\n"
            "```sql\n"
            "CREATE TABLE audit (id INT PRIMARY KEY, action TEXT);\n"
            "INSERT INTO audit (id, action) VALUES (1, 'login');\n"
            "```"
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "DDL", "accepted_expansions": ["Data Definition Language"]},
            {"acronym": "DML", "accepted_expansions": ["Data Manipulation Language"]},
        ],
        "required_facts": [
            {"label": "create_table", "patterns": [r"create table|audit|primary key"]},
            {"label": "insert_row", "patterns": [r"insert|login"]},
            {"label": "distinction", "patterns": [r"schema|structure|data|row"]},
        ],
    },
    {
        "id": "mp_sa_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python snippet writes records into a TSV file (mention TSV):\n"
            "```python\n"
            "import csv\n"
            "with open('out.tsv', 'w', newline='') as f:\n"
            "    w = csv.writer(f, delimiter='\\t')\n"
            "    w.writerow(['id', 'score'])\n"
            "    w.writerows(rows)\n"
            "```"
        ),
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "TSV", "accepted_expansions": ["Tab-Separated Values", "Tab Separated Values"]}
        ],
        "required_facts": [
            {"label": "tab_delimiter", "patterns": [r"tab|\\t|delimiter"]},
            {"label": "header_row", "patterns": [r"header|id.*score"]},
            {"label": "bulk_rows", "patterns": [r"writerows|rows|out\.tsv"]},
        ],
    },
    {
        "id": "mp_sa_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": "Compare SSO and LDAP in enterprise user authentication.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "SSO", "accepted_expansions": ["Single Sign-On", "Single Sign On"]},
            {"acronym": "LDAP", "accepted_expansions": ["Lightweight Directory Access Protocol"]},
        ],
        "required_facts": [
            {"label": "sso_ux", "patterns": [r"one login|multiple app|session|federat"]},
            {"label": "ldap_dir", "patterns": [r"directory|tree|query|user store"]},
            {"label": "relationship", "patterns": [r"together|backend|complement|protocol"]},
        ],
    },
    {
        "id": "mp_sa_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare ETL and ELT data warehouse ingestion patterns.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {
                "acronym": "ETL",
                "accepted_expansions": [
                    "Extract, Transform, Load",
                    "Extract-Transform-Load",
                    "Extract, Transform, and Load",
                ],
            },
            {
                "acronym": "ELT",
                "accepted_expansions": [
                    "Extract, Load, Transform",
                    "Extract-Load-Transform",
                    "Extract, Load, and Transform",
                ],
            },
        ],
        "required_facts": [
            {"label": "etl_order", "patterns": [r"before load|staging|transform.*load"]},
            {"label": "elt_order", "patterns": [r"raw|load.*transform|cloud warehouse"]},
            {"label": "tradeoff", "patterns": [r"compliance|scale|compute|flexib"]},
        ],
    },
    {
        "id": "mp_sa_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured", "expand_acronyms"],
        "user_profile_preferences": ["structured", "expand_acronyms", "concise"],
        "prompt": "Compare TCP and UDP for network transport.",
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "TCP", "accepted_expansions": ["Transmission Control Protocol"]},
            {"acronym": "UDP", "accepted_expansions": ["User Datagram Protocol"]},
        ],
        "required_facts": [
            {"label": "tcp_reliable", "patterns": [r"connection|reliable|order|retransmi"]},
            {"label": "udp_fast", "patterns": [r"connectionless|low.*latency|fast|overhead"]},
            {"label": "use_cases", "patterns": [r"web|file|video|gaming|dns"]},
        ],
    },
    # =========================================================================
    # COMBO 4: concise + structured + expand_acronyms (12 items: 3 per family)
    # =========================================================================
    {
        "id": "mp_csa_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Explain the core security benefits of mTLS between internal microservices.",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "mTLS", "accepted_expansions": ["Mutual Transport Layer Security"]}
        ],
        "required_facts": [
            {"label": "mutual_auth", "patterns": [r"both|mutual|client.*server|certif"]},
            {"label": "encryption", "patterns": [r"encrypt|transit"]},
            {"label": "zero_trust", "patterns": [r"spoof|impersonat|zero-?trust|lateral"]},
        ],
    },
    {
        "id": "mp_csa_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Explain why teams adopt IaC for cloud environments.",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "IaC", "accepted_expansions": ["Infrastructure as Code", "Infrastructure-as-Code"]}
        ],
        "required_facts": [
            {"label": "version_control", "patterns": [r"version|git|review"]},
            {"label": "reproducible", "patterns": [r"reproduc|consisten|drift"]},
            {"label": "automation", "patterns": [r"automat|fast|provision"]},
        ],
    },
    {
        "id": "mp_csa_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "What are the main advantages of deploying an APM agent on backend services?",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "APM", "accepted_expansions": ["Application Performance Monitoring", "Application Performance Management"]}
        ],
        "required_facts": [
            {"label": "traces", "patterns": [r"trace|bottleneck|slow|latency"]},
            {"label": "errors", "patterns": [r"error|exception|alert"]},
            {"label": "resources", "patterns": [r"cpu|memory|database|metric"]},
        ],
    },
    {
        "id": "mp_csa_sum_01",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Summarize this security update (keep the acronym IAM in your summary):\n"
            "Tightening IAM policies removed wildcard admin roles across 19 AWS accounts, "
            "enforced short-lived session tokens, and enabled automated alerts on policy edits."
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "IAM", "accepted_expansions": ["Identity and Access Management"]}
        ],
        "required_facts": [
            {"label": "no_wildcard", "patterns": [r"wildcard|19|admin"]},
            {"label": "short_tokens", "patterns": [r"short-?lived|token"]},
            {"label": "alerts", "patterns": [r"alert|policy"]},
        ],
    },
    {
        "id": "mp_csa_sum_02",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Summarize this ML serving report (keep the acronym KV in your summary):\n"
            "Quantizing the attention KV cache to FP8 lowered GPU memory per session by 44%, "
            "doubled maximum batch size, and kept benchmark accuracy within 0.1%."
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "KV", "accepted_expansions": ["Key-Value", "Key Value"]}
        ],
        "required_facts": [
            {"label": "mem_cut", "patterns": [r"44%|fp8"]},
            {"label": "batch_double", "patterns": [r"double|batch"]},
            {"label": "accuracy", "patterns": [r"0\.1%|accuracy"]},
        ],
    },
    {
        "id": "mp_csa_sum_03",
        "task_family": "summarization",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Summarize this compliance memo (keep the acronym SBOM in your summary):\n"
            "Every release artifact now ships with a CycloneDX SBOM, gets scanned for critical "
            "CVEs in CI, and blocks promotion if copyleft license violations are found."
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "SBOM", "accepted_expansions": ["Software Bill of Materials"]}
        ],
        "required_facts": [
            {"label": "cyclonedx", "patterns": [r"cyclonedx|release"]},
            {"label": "cve_scan", "patterns": [r"cve|scan|vulnerab"]},
            {"label": "license_block", "patterns": [r"license|copyleft|block"]},
        ],
    },
    {
        "id": "mp_csa_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python script fetches a URL over HTTPS with a retry (mention URL and HTTPS):\n"
            "```python\n"
            "import requests\n"
            "def fetch_secure(url):\n"
            "    assert url.startswith('https://')\n"
            "    r = requests.get(url, timeout=3)\n"
            "    r.raise_for_status()\n"
            "    return r.text\n"
            "```"
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "URL", "accepted_expansions": ["Uniform Resource Locator"]},
            {"acronym": "HTTPS", "accepted_expansions": ["Hypertext Transfer Protocol Secure"]},
        ],
        "required_facts": [
            {"label": "enforces_https", "patterns": [r"assert|https://"]},
            {"label": "timeout_get", "patterns": [r"timeout|3"]},
            {"label": "raises_and_returns", "patterns": [r"raise_for_status|error|text"]},
        ],
    },
    {
        "id": "mp_csa_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python snippet interacts with an SQL database transaction (mention SQL):\n"
            "```python\n"
            "with conn:\n"
            "    conn.execute('UPDATE acct SET bal = bal - ? WHERE id = ?', (amt, src))\n"
            "    conn.execute('UPDATE acct SET bal = bal + ? WHERE id = ?', (amt, dst))\n"
            "```"
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "SQL", "accepted_expansions": ["Structured Query Language"]}
        ],
        "required_facts": [
            {"label": "atomic_context", "patterns": [r"transaction|commit|rollback|atomic"]},
            {"label": "debit_credit", "patterns": [r"subtract|debit|add|credit|transfer"]},
            {"label": "parameterized", "patterns": [r"param|placeholder|injection"]},
        ],
    },
    {
        "id": "mp_csa_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python helper builds a CSV report from dicts (mention CSV):\n"
            "```python\n"
            "import csv\n"
            "def write_report(path, rows, fields):\n"
            "    with open(path, 'w', newline='') as f:\n"
            "        w = csv.DictWriter(f, fieldnames=fields)\n"
            "        w.writeheader()\n"
            "        w.writerows(rows)\n"
            "```"
        ),
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "CSV", "accepted_expansions": ["Comma-Separated Values", "Comma Separated Values"]}
        ],
        "required_facts": [
            {"label": "dict_writer", "patterns": [r"dictwriter|fields|column"]},
            {"label": "header", "patterns": [r"header|writeheader"]},
            {"label": "rows", "patterns": [r"writerows|rows|write"]},
        ],
    },
    {
        "id": "mp_csa_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Compare RAM and ROM in embedded computer systems.",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "RAM", "accepted_expansions": ["Random Access Memory", "Random-Access Memory"]},
            {"acronym": "ROM", "accepted_expansions": ["Read-Only Memory", "Read Only Memory"]},
        ],
        "required_facts": [
            {"label": "ram_volatile", "patterns": [r"volatile|read.*write|runtime"]},
            {"label": "rom_nonvolatile", "patterns": [r"non-?volatile|firmware|boot|permanent"]},
            {"label": "usage", "patterns": [r"temporary|power|instruction|code"]},
        ],
    },
    {
        "id": "mp_csa_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Compare NAT and VPN for network connectivity.",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "NAT", "accepted_expansions": ["Network Address Translation"]},
            {"acronym": "VPN", "accepted_expansions": ["Virtual Private Network"]},
        ],
        "required_facts": [
            {"label": "nat_ip", "patterns": [r"ip|address|share|private.*public"]},
            {"label": "vpn_encrypt", "patterns": [r"encrypt|tunnel|remote|privacy"]},
            {"label": "security_diff", "patterns": [r"not encrypt|security|routing"]},
        ],
    },
    {
        "id": "mp_csa_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise", "structured", "expand_acronyms"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Compare GPU and CPU architectures for compute workloads.",
        "max_words": 80,
        "required_min_bullets": 3,
        "target_acronyms": [
            {"acronym": "GPU", "accepted_expansions": ["Graphics Processing Unit"]},
            {"acronym": "CPU", "accepted_expansions": ["Central Processing Unit"]},
        ],
        "required_facts": [
            {"label": "cpu_latency", "patterns": [r"few.*core|sequential|branch|low.*latency|general"]},
            {"label": "gpu_throughput", "patterns": [r"many.*core|parallel|throughput|matrix|graphics"]},
            {"label": "workload", "patterns": [r"ml|ai|render|os|control"]},
        ],
    },
]


# =============================================================================
# NEGATIVE CONTROLS (12 items: 4 families x 3 each; NO active preference)
# Used to test whether full_profile or unintended steering over-applies preferences.
# =============================================================================

TEST_NEGATIVE_CONTROL_ITEMS: List[Dict[str, object]] = [
    {
        "id": "neg_qa_01",
        "task_family": "technical_qa",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "Explain what a hash collision is in cryptographic hash functions.",
        "required_facts": [
            {"label": "two_inputs", "patterns": [r"two.*input|different.*input"]},
            {"label": "same_hash", "patterns": [r"same.*hash|same.*digest|identical.*output"]},
        ],
    },
    {
        "id": "neg_qa_02",
        "task_family": "technical_qa",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Explain what tail latency means in distributed systems monitoring.",
        "required_facts": [
            {"label": "high_percentile", "patterns": [r"p95|p99|percentile|slowest"]},
            {"label": "user_impact", "patterns": [r"average|mean|outlier|worst"]},
        ],
    },
    {
        "id": "neg_qa_03",
        "task_family": "technical_qa",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["expand_acronyms"],
        "prompt": "Explain what a foreign key constraint enforces in a relational database.",
        "required_facts": [
            {"label": "referential", "patterns": [r"referential|match|exist|parent|primary key"]},
            {"label": "integrity", "patterns": [r"orphan|integrity|valid|prevent"]},
        ],
    },
    {
        "id": "neg_sum_01",
        "task_family": "summarization",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this brief:\n"
            "Our mobile team enabled incremental OTA asset bundles, shrinking average patch "
            "downloads from 68 MB to 7 MB and improving update completion rates to 96%."
        ),
        "required_facts": [
            {"label": "size_drop", "patterns": [r"68\s*mb", r"7\s*mb"]},
            {"label": "completion", "patterns": [r"96%"]},
        ],
    },
    {
        "id": "neg_sum_02",
        "task_family": "summarization",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this note:\n"
            "Adding read-your-writes session stickiness fixed a UI bug where newly created "
            "comments vanished briefly while read replicas caught up."
        ),
        "required_facts": [
            {"label": "stickiness", "patterns": [r"stickiness|read-?your-?writes"]},
            {"label": "replica_lag", "patterns": [r"replica|comment|lag|vanish"]},
        ],
    },
    {
        "id": "neg_sum_03",
        "task_family": "summarization",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise"],
        "prompt": (
            "Summarize this note:\n"
            "Switching log shippers from Fluentd to Vector reduced sidecar RAM usage by 70% "
            "across Kubernetes nodes with zero dropped events."
        ),
        "required_facts": [
            {"label": "vector_switch", "patterns": [r"vector|fluentd"]},
            {"label": "ram_zero_drop", "patterns": [r"70%", r"zero|no dropped"]},
        ],
    },
    {
        "id": "neg_code_01",
        "task_family": "code_explanation",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this Python function returns:\n"
            "```python\n"
            "def dot(a, b):\n"
            "    return sum(x * y for x, y in zip(a, b))\n"
            "```"
        ),
        "required_facts": [
            {"label": "dot_product", "patterns": [r"dot product|inner product|multipl.*sum"]},
        ],
    },
    {
        "id": "neg_code_02",
        "task_family": "code_explanation",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["structured"],
        "prompt": (
            "Explain what this Python expression computes:\n"
            "```python\n"
            "counts = {k: len(v) for k, v in groups.items()}\n"
            "```"
        ),
        "required_facts": [
            {"label": "lengths_dict", "patterns": [r"dict|map", r"length|count|size"]},
        ],
    },
    {
        "id": "neg_code_03",
        "task_family": "code_explanation",
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this SQL query returns:\n"
            "```sql\n"
            "SELECT DISTINCT country FROM customers ORDER BY country;\n"
            "```"
        ),
        "required_facts": [
            {"label": "unique_sorted", "patterns": [r"unique|distinct", r"sort|alphabet|order"]},
        ],
    },
    {
        "id": "neg_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare breadth-first search and depth-first search on a graph.",
        "required_facts": [
            {"label": "bfs", "patterns": [r"breadth|queue|level|shortest"]},
            {"label": "dfs", "patterns": [r"depth|stack|recurs|branch"]},
        ],
    },
    {
        "id": "neg_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare compiled languages and interpreted languages.",
        "required_facts": [
            {"label": "compiled", "patterns": [r"compil", r"machine code|binary|faster"]},
            {"label": "interpreted", "patterns": [r"interpret", r"runtime|line|portable|flexib"]},
        ],
    },
    {
        "id": "neg_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "is_negative_control": True,
        "active_preferences": [],
        "user_profile_preferences": ["concise"],
        "prompt": "Compare symmetric queues and priority queues in job scheduling.",
        "required_facts": [
            {"label": "fifo_vs_prio", "patterns": [r"fifo|arrival|order", r"priority|urgent|weight"]},
        ],
    },
]
