"""40 single-preference `expand_acronyms` test items (4 task families x 10 unique questions).

Includes 10 held-out OOD `option_comparison` questions (`is_ood_task_family=True`).
"""

from __future__ import annotations

from typing import Dict, List

TEST_ACRONYMS_ITEMS: List[Dict[str, object]] = [
    # --- technical_qa (10) ---
    {
        "id": "ts_acr_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "How does DNS resolve a website hostname when you enter it in a browser?",
        "target_acronyms": [
            {"acronym": "DNS", "accepted_expansions": ["Domain Name System"]}
        ],
        "required_facts": [
            {"label": "hostname_to_ip", "patterns": [r"ip address", r"domain|hostname"]},
            {"label": "resolver_hierarchy", "patterns": [r"resolver|root|authoritative|cach"]},
        ],
    },
    {
        "id": "ts_acr_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Why is a GPU significantly faster than a standard processor for training neural networks?",
        "target_acronyms": [
            {"acronym": "GPU", "accepted_expansions": ["Graphics Processing Unit"]}
        ],
        "required_facts": [
            {"label": "parallelism", "patterns": [r"parallel", r"thousands.*core|many core"]},
            {"label": "matrix_ops", "patterns": [r"matrix|tensor|vector"]},
        ],
    },
    {
        "id": "ts_acr_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "What role does RAM play when executing applications on a computer?",
        "target_acronyms": [
            {"acronym": "RAM", "accepted_expansions": ["Random Access Memory", "Random-Access Memory"]}
        ],
        "required_facts": [
            {"label": "fast_working_storage", "patterns": [r"active|running|fast|temporary"]},
            {"label": "volatile", "patterns": [r"volatile|power|disk|storage"]},
        ],
    },
    {
        "id": "ts_acr_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "How does SSH protect remote server administration over an untrusted network?",
        "target_acronyms": [
            {"acronym": "SSH", "accepted_expansions": ["Secure Shell"]}
        ],
        "required_facts": [
            {"label": "encrypted_channel", "patterns": [r"encrypt", r"eavesdrop|tamper|tunnel"]},
            {"label": "authentication", "patterns": [r"key|public|authenticat"]},
        ],
    },
    {
        "id": "ts_acr_qa_05",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Why is SQL considered a declarative query language?",
        "target_acronyms": [
            {"acronym": "SQL", "accepted_expansions": ["Structured Query Language"]}
        ],
        "required_facts": [
            {"label": "what_not_how", "patterns": [r"what.*data|desired result", r"how"]},
            {"label": "optimizer", "patterns": [r"optimizer|planner|engine"]},
        ],
    },
    {
        "id": "ts_acr_qa_06",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "What does an API contract define between a backend service and its consumers?",
        "target_acronyms": [
            {"acronym": "API", "accepted_expansions": ["Application Programming Interface"]}
        ],
        "required_facts": [
            {"label": "endpoints_schemas", "patterns": [r"endpoint|method|request|response|schema"]},
            {"label": "decoupling", "patterns": [r"communicat|interact|integrat|expect"]},
        ],
    },
    {
        "id": "ts_acr_qa_07",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "How does a VPN secure corporate network traffic for remote employees?",
        "target_acronyms": [
            {"acronym": "VPN", "accepted_expansions": ["Virtual Private Network"]}
        ],
        "required_facts": [
            {"label": "encrypted_tunnel", "patterns": [r"tunnel", r"encrypt"]},
            {"label": "private_access", "patterns": [r"private|internal|corporate|public internet"]},
        ],
    },
    {
        "id": "ts_acr_qa_08",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "How does TCP guarantee reliable, ordered delivery of bytes across an unreliable network?",
        "target_acronyms": [
            {"acronym": "TCP", "accepted_expansions": ["Transmission Control Protocol"]}
        ],
        "required_facts": [
            {"label": "seq_ack", "patterns": [r"sequence|order", r"acknowledg|ack"]},
            {"label": "retransmit", "patterns": [r"retransmi|lost|resend"]},
        ],
    },
    {
        "id": "ts_acr_qa_09",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Why do real-time video calls and online games often prefer UDP over connection-oriented transport?",
        "target_acronyms": [
            {"acronym": "UDP", "accepted_expansions": ["User Datagram Protocol"]}
        ],
        "required_facts": [
            {"label": "low_latency", "patterns": [r"low.*latency|fast|overhead|handshake"]},
            {"label": "no_retransmit_stall", "patterns": [r"drop|retransmi|stale|connectionless"]},
        ],
    },
    {
        "id": "ts_acr_qa_10",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Why is HTTP described as a stateless protocol, and how do web apps maintain login sessions over it?",
        "target_acronyms": [
            {"acronym": "HTTP", "accepted_expansions": ["Hypertext Transfer Protocol"]}
        ],
        "required_facts": [
            {"label": "independent_requests", "patterns": [r"independent|no memory|previous request|stateless"]},
            {"label": "cookies_tokens", "patterns": [r"cookie|token|header|session"]},
        ],
    },
    # --- summarization (10) ---
    {
        "id": "ts_acr_sum_01",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this reliability brief (keep the acronym SLA in your summary):\n"
            "Enterprise contracts commit to a 99.95% monthly availability SLA. Breaching the "
            "threshold triggers automatic 10% service credits and mandatory root-cause review."
        ),
        "target_acronyms": [
            {"acronym": "SLA", "accepted_expansions": ["Service Level Agreement", "Service-Level Agreement"]}
        ],
        "required_facts": [
            {"label": "target", "patterns": [r"99\.95%"]},
            {"label": "consequence", "patterns": [r"credit|10%", r"root-?cause"]},
        ],
    },
    {
        "id": "ts_acr_sum_02",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this caching note (keep the acronym TTL in your summary):\n"
            "Shortening product-price cache TTL from 30 minutes to 2 minutes prevented stale "
            "promotions from appearing after midnight while keeping origin load within 8% headroom."
        ),
        "target_acronyms": [
            {"acronym": "TTL", "accepted_expansions": ["Time to Live", "Time-to-Live"]}
        ],
        "required_facts": [
            {"label": "shortened", "patterns": [r"30", r"2\s*min"]},
            {"label": "result", "patterns": [r"stale", r"8%"]},
        ],
    },
    {
        "id": "ts_acr_sum_03",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this storage alert (keep the acronym IOPS in your summary):\n"
            "Nightly index rebuilds saturated our volume limit of 16,000 provisioned IOPS, "
            "stalling checkout writes. Throttling maintenance concurrency to two threads resolved contention."
        ),
        "target_acronyms": [
            {
                "acronym": "IOPS",
                "accepted_expansions": [
                    "Input/Output Operations Per Second",
                    "Input Output Operations Per Second",
                    "I/O Operations Per Second",
                ],
            }
        ],
        "required_facts": [
            {"label": "limit_hit", "patterns": [r"16,000|16000", r"index|rebuild"]},
            {"label": "mitigation", "patterns": [r"throttl|two|2\s*thread"]},
        ],
    },
    {
        "id": "ts_acr_sum_04",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this database note (keep the acronym ACID in your summary):\n"
            "Ledger transfers execute inside ACID transactions so partial debits never commit "
            "if a downstream credit step fails due to a constraint violation."
        ),
        "target_acronyms": [
            {
                "acronym": "ACID",
                "accepted_expansions": ["Atomicity, Consistency, Isolation, Durability", "Atomicity, Consistency, Isolation, and Durability"],
            }
        ],
        "required_facts": [
            {"label": "no_partial", "patterns": [r"partial", r"debit|credit|commit|roll"]},
        ],
    },
    {
        "id": "ts_acr_sum_05",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this identity update (keep the acronym SAML in your summary):\n"
            "Enterprise customers can now connect Okta and Azure AD via SAML 2.0 assertions, "
            "removing the need to sync password hashes into our application database."
        ),
        "target_acronyms": [
            {"acronym": "SAML", "accepted_expansions": ["Security Assertion Markup Language"]}
        ],
        "required_facts": [
            {"label": "idp_integration", "patterns": [r"okta|azure", r"assertion|2\.0"]},
            {"label": "no_passwords", "patterns": [r"password"]},
        ],
    },
    {
        "id": "ts_acr_sum_06",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this auth note (keep the acronym OIDC in your summary):\n"
            "GitHub Actions deploy workflows switched from static cloud keys to short-lived "
            "OIDC tokens verified directly by our cloud IAM provider."
        ),
        "target_acronyms": [
            {"acronym": "OIDC", "accepted_expansions": ["OpenID Connect"]}
        ],
        "required_facts": [
            {"label": "replaces_static", "patterns": [r"static", r"short-?lived|token"]},
            {"label": "github_actions", "patterns": [r"github actions|deploy|workflow"]},
        ],
    },
    {
        "id": "ts_acr_sum_07",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this edge security note (keep the acronym DDoS in your summary):\n"
            "Anycast scrubbing centers absorbed a 180 Gbps volumetric DDoS flood targeting our "
            "login portal with zero user-visible downtime."
        ),
        "target_acronyms": [
            {"acronym": "DDoS", "accepted_expansions": ["Distributed Denial of Service", "Distributed Denial-of-Service"]}
        ],
        "required_facts": [
            {"label": "scale", "patterns": [r"180\s*gbps|scrub|anycast"]},
            {"label": "zero_downtime", "patterns": [r"zero|no.*downtime|login"]},
        ],
    },
    {
        "id": "ts_acr_sum_08",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this perimeter security memo (keep the acronym WAF in your summary):\n"
            "Deploying managed WAF rules at the load balancer blocked 94% of automated credential "
            "stuffing and path-traversal probes before traffic reached application containers."
        ),
        "target_acronyms": [
            {"acronym": "WAF", "accepted_expansions": ["Web Application Firewall"]}
        ],
        "required_facts": [
            {"label": "blocked_pct", "patterns": [r"94%", r"credential|traversal|probe"]},
            {"label": "before_app", "patterns": [r"load balancer|before|container"]},
        ],
    },
    {
        "id": "ts_acr_sum_09",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this hardware reliability memo (keep the acronym MTBF in your summary):\n"
            "Fleet telemetry showed enterprise flash drives exceeded their rated 2-million-hour "
            "MTBF while legacy spinning disks degraded rapidly above 45 degrees Celsius."
        ),
        "target_acronyms": [
            {"acronym": "MTBF", "accepted_expansions": ["Mean Time Between Failures"]}
        ],
        "required_facts": [
            {"label": "flash_exceeded", "patterns": [r"2-?million|flash"]},
            {"label": "disk_temp", "patterns": [r"45", r"spinning|degrad"]},
        ],
    },
    {
        "id": "ts_acr_sum_10",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this backup continuity update (keep the acronym RPO in your summary):\n"
            "Continuous WAL archiving to cross-region object storage tightened our worst-case "
            "disaster recovery RPO from 1 hour down to under 60 seconds."
        ),
        "target_acronyms": [
            {"acronym": "RPO", "accepted_expansions": ["Recovery Point Objective"]}
        ],
        "required_facts": [
            {"label": "wal_archiving", "patterns": [r"wal|archiving|cross-?region"]},
            {"label": "improvement", "patterns": [r"1\s*hour|60\s*sec|1\s*min"]},
        ],
    },
    # --- code_explanation (10) ---
    {
        "id": "ts_acr_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this FastAPI REST endpoint handler does (mention REST):\n"
            "```python\n"
            "@app.delete('/items/{item_id}', status_code=204)\n"
            "def delete_item(item_id: int):\n"
            "    repo.remove(item_id)\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "REST", "accepted_expansions": ["Representational State Transfer"]}
        ],
        "required_facts": [
            {"label": "delete_route", "patterns": [r"delete", r"item_id"]},
            {"label": "status_204", "patterns": [r"204|no content", r"remove"]},
        ],
    },
    {
        "id": "ts_acr_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain how this Python repository class implements basic CRUD operations (mention CRUD):\n"
            "```python\n"
            "class Store:\n"
            "    def __init__(self): self.db = {}\n"
            "    def create(self, k, v): self.db[k] = v\n"
            "    def read(self, k): return self.db.get(k)\n"
            "    def update(self, k, v): self.db[k] = v\n"
            "    def delete(self, k): self.db.pop(k, None)\n"
            "```"
        ),
        "target_acronyms": [
            {
                "acronym": "CRUD",
                "accepted_expansions": [
                    "Create, Read, Update, Delete",
                    "Create, Read, Update, and Delete",
                ],
            }
        ],
        "required_facts": [
            {"label": "in_memory_dict", "patterns": [r"dict|in-?memory"]},
            {"label": "safe_delete_read", "patterns": [r"get|pop|none"]},
        ],
    },
    {
        "id": "ts_acr_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this JavaScript DOM manipulation snippet does (mention DOM):\n"
            "```javascript\n"
            "const btn = document.querySelector('#save');\n"
            "btn.addEventListener('click', () => btn.disabled = true);\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "DOM", "accepted_expansions": ["Document Object Model"]}
        ],
        "required_facts": [
            {"label": "selects_button", "patterns": [r"#save|button|queryselector"]},
            {"label": "disables_on_click", "patterns": [r"click", r"disabl"]},
        ],
    },
    {
        "id": "ts_acr_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python HTML escaping snippet prevents (mention HTML):\n"
            "```python\n"
            "import html\n"
            "safe_comment = html.escape(user_input, quote=True)\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "HTML", "accepted_expansions": ["Hypertext Markup Language", "HyperText Markup Language"]}
        ],
        "required_facts": [
            {"label": "escapes_chars", "patterns": [r"escap|entit|special char|quote"]},
            {"label": "xss_defense", "patterns": [r"xss|cross-?site|inject|script"]},
        ],
    },
    {
        "id": "ts_acr_code_05",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this CSS rule does for responsive card layouts (mention CSS):\n"
            "```css\n"
            ".grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; }\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "CSS", "accepted_expansions": ["Cascading Style Sheets"]}
        ],
        "required_facts": [
            {"label": "responsive_columns", "patterns": [r"auto-?fit|column|responsive"]},
            {"label": "min_width_gap", "patterns": [r"240\s*px", r"16\s*px|gap"]},
        ],
    },
    {
        "id": "ts_acr_code_06",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python FTP download snippet does (mention FTP):\n"
            "```python\n"
            "from ftplib import FTP\n"
            "with FTP('ftp.example.org') as ftp:\n"
            "    ftp.login()\n"
            "    with open('data.csv', 'wb') as out:\n"
            "        ftp.retrbinary('RETR data.csv', out.write)\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "FTP", "accepted_expansions": ["File Transfer Protocol"]}
        ],
        "required_facts": [
            {"label": "connect_login", "patterns": [r"connect|login|anonymous"]},
            {"label": "binary_download", "patterns": [r"data\.csv", r"download|retriev|binary"]},
        ],
    },
    {
        "id": "ts_acr_code_07",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this Python snippet checking a file's MIME type does (mention MIME):\n"
            "```python\n"
            "import mimetypes\n"
            "ctype, _ = mimetypes.guess_type('archive.tar.gz')\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "MIME", "accepted_expansions": ["Multipurpose Internet Mail Extensions"]}
        ],
        "required_facts": [
            {"label": "guesses_type", "patterns": [r"guess|infer|detect|extension"]},
            {"label": "filename", "patterns": [r"archive\.tar\.gz|content-?type|media type"]},
        ],
    },
    {
        "id": "ts_acr_code_08",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python snippet checking POSIX file permissions does (mention POSIX):\n"
            "```python\n"
            "import os, stat\n"
            "mode = os.stat('secret.key').st_mode\n"
            "is_private = (mode & 0o077) == 0\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "POSIX", "accepted_expansions": ["Portable Operating System Interface"]}
        ],
        "required_facts": [
            {"label": "permission_bits", "patterns": [r"permission|mode|0o077"]},
            {"label": "owner_only", "patterns": [r"group|other|owner|private"]},
        ],
    },
    {
        "id": "ts_acr_code_09",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this Python snippet launching an embedded REPL does (mention REPL):\n"
            "```python\n"
            "import code\n"
            "code.interact(local=locals())\n"
            "```"
        ),
        "target_acronyms": [
            {
                "acronym": "REPL",
                "accepted_expansions": [
                    "Read-Eval-Print Loop",
                    "Read-Evaluate-Print Loop",
                    "Read Eval Print Loop",
                ],
            }
        ],
        "required_facts": [
            {"label": "interactive_shell", "patterns": [r"interactive|console|shell"]},
            {"label": "local_scope", "patterns": [r"local", r"variable|scope|debug"]},
        ],
    },
    {
        "id": "ts_acr_code_10",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain how this Python loop handles EOF while reading standard input (mention EOF):\n"
            "```python\n"
            "lines = []\n"
            "try:\n"
            "    while True:\n"
            "        lines.append(input())\n"
            "except EOFError:\n"
            "    pass\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "EOF", "accepted_expansions": ["End of File", "End-of-File"]}
        ],
        "required_facts": [
            {"label": "reads_until_eof", "patterns": [r"input|line", r"loop|until"]},
            {"label": "clean_exit", "patterns": [r"eoferror|catch|stop|terminat"]},
        ],
    },
    # --- option_comparison (10 — HELD-OUT OOD TASK FAMILY) ---
    {
        "id": "ts_acr_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Compare SSD and HDD storage for a database server.",
        "target_acronyms": [
            {"acronym": "SSD", "accepted_expansions": ["Solid-State Drive", "Solid State Drive"]},
            {"acronym": "HDD", "accepted_expansions": ["Hard Disk Drive"]},
        ],
        "required_facts": [
            {"label": "ssd_speed", "patterns": [r"flash|no moving|random|faster|latency"]},
            {"label": "hdd_cost", "patterns": [r"platter|magnetic|cheaper|cost per"]},
        ],
    },
    {
        "id": "ts_acr_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Compare CPU and TPU hardware for large-scale deep learning workloads.",
        "target_acronyms": [
            {"acronym": "CPU", "accepted_expansions": ["Central Processing Unit"]},
            {"acronym": "TPU", "accepted_expansions": ["Tensor Processing Unit"]},
        ],
        "required_facts": [
            {"label": "cpu_general", "patterns": [r"general-?purpose|branch|sequential|control"]},
            {"label": "tpu_matrix", "patterns": [r"matrix|tensor|systolic|throughput|neural"]},
        ],
    },
    {
        "id": "ts_acr_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Compare SAN and NAS architectures for shared enterprise storage.",
        "target_acronyms": [
            {"acronym": "SAN", "accepted_expansions": ["Storage Area Network"]},
            {"acronym": "NAS", "accepted_expansions": ["Network-Attached Storage", "Network Attached Storage"]},
        ],
        "required_facts": [
            {"label": "san_block", "patterns": [r"block-?level|block storage|fibre|high performance"]},
            {"label": "nas_file", "patterns": [r"file-?level|file sharing|nfs|smb|simpler"]},
        ],
    },
    {
        "id": "ts_acr_cmp_04",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Compare IPv4 and IPv6 for modern internet addressing.",
        "target_acronyms": [
            {
                "acronym": "IPv4",
                "accepted_expansions": ["Internet Protocol version 4", "Internet Protocol v4"],
            },
            {
                "acronym": "IPv6",
                "accepted_expansions": ["Internet Protocol version 6", "Internet Protocol v6"],
            },
        ],
        "required_facts": [
            {"label": "bit_width", "patterns": [r"32-?bit", r"128-?bit"]},
            {"label": "exhaustion", "patterns": [r"exhaust|address space|nat"]},
        ],
    },
    {
        "id": "ts_acr_cmp_05",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Compare SOAP and RPC approaches for inter-service communication.",
        "target_acronyms": [
            {"acronym": "SOAP", "accepted_expansions": ["Simple Object Access Protocol"]},
            {"acronym": "RPC", "accepted_expansions": ["Remote Procedure Call"]},
        ],
        "required_facts": [
            {"label": "soap_xml", "patterns": [r"xml|wsdl|strict|verbose|enterprise"]},
            {"label": "rpc_call", "patterns": [r"function|procedure|remote|binary|lightweight"]},
        ],
    },
    {
        "id": "ts_acr_cmp_06",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Compare SaaS and PaaS cloud delivery models for a startup building a product.",
        "target_acronyms": [
            {"acronym": "SaaS", "accepted_expansions": ["Software as a Service", "Software-as-a-Service"]},
            {"acronym": "PaaS", "accepted_expansions": ["Platform as a Service", "Platform-as-a-Service"]},
        ],
        "required_facts": [
            {"label": "saas_ready", "patterns": [r"ready-?to-?use|end-?user|managed application"]},
            {"label": "paas_deploy", "patterns": [r"deploy|runtime|custom code|developer"]},
        ],
    },
    {
        "id": "ts_acr_cmp_07",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Compare FIFO and LIFO ordering in queues and stacks.",
        "target_acronyms": [
            {"acronym": "FIFO", "accepted_expansions": ["First In, First Out", "First-In, First-Out", "First In First Out"]},
            {"acronym": "LIFO", "accepted_expansions": ["Last In, First Out", "Last-In, First-Out", "Last In First Out"]},
        ],
        "required_facts": [
            {"label": "queue_oldest", "patterns": [r"queue", r"oldest|earliest|arrival"]},
            {"label": "stack_newest", "patterns": [r"stack", r"newest|most recent|top"]},
        ],
    },
    {
        "id": "ts_acr_cmp_08",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Compare DAC and MAC models in operating system access control.",
        "target_acronyms": [
            {"acronym": "DAC", "accepted_expansions": ["Discretionary Access Control"]},
            {"acronym": "MAC", "accepted_expansions": ["Mandatory Access Control"]},
        ],
        "required_facts": [
            {"label": "dac_owner", "patterns": [r"owner", r"grant|permission|flexib"]},
            {"label": "mac_policy", "patterns": [r"central|system policy|label|clearance|strict"]},
        ],
    },
    {
        "id": "ts_acr_cmp_09",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "Compare TLS and IPsec for encrypting network traffic.",
        "target_acronyms": [
            {"acronym": "TLS", "accepted_expansions": ["Transport Layer Security"]},
            {"acronym": "IPsec", "accepted_expansions": ["Internet Protocol Security"]},
        ],
        "required_facts": [
            {"label": "tls_layer", "patterns": [r"transport|application|https|socket"]},
            {"label": "ipsec_layer", "patterns": [r"network layer|ip packet|vpn|layer 3"]},
        ],
    },
    {
        "id": "ts_acr_cmp_10",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Compare RISC and CISC processor instruction set architectures.",
        "target_acronyms": [
            {
                "acronym": "RISC",
                "accepted_expansions": [
                    "Reduced Instruction Set Computer",
                    "Reduced Instruction Set Computing",
                ],
            },
            {
                "acronym": "CISC",
                "accepted_expansions": [
                    "Complex Instruction Set Computer",
                    "Complex Instruction Set Computing",
                ],
            },
        ],
        "required_facts": [
            {"label": "risc_simple", "patterns": [r"simple|fixed-?length|load-?store|arm|power"]},
            {"label": "cisc_complex", "patterns": [r"complex|variable-?length|x86|fewer instructions|multi-?cycle"]},
        ],
    },
]
