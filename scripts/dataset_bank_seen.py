"""Disjoint item banks for `extraction` (108 pairs) and `validation` (36 examples).

CRITICAL VALIDITY INVARIANT:
- Only the 3 SEEN task families appear here: `technical_qa`, `summarization`, `code_explanation`.
- The held-out OOD task family (`option_comparison`) is STRICTLY EXCLUDED.
- All technical topics, acronyms, passages, and code snippets here are disjoint from all test splits.
"""

from __future__ import annotations

from typing import Dict, List

# ---------------------------------------------------------------------------
# EXTRACTION SPLIT BANK (3 seen families x 12 unique items x 3 preferences = 108 pairs)
# Each item is paired across preferences? NO: to prevent prompt reuse across preferences
# and maximize activation diversity, we provide 36 unique topics per seen family (12 per pref)!
# ---------------------------------------------------------------------------

EXTRACTION_QA_CONCISE: List[str] = [
    "Explain how a CPU branch predictor reduces pipeline stalls.",
    "What is the role of a kernel page table in virtual memory?",
    "How does TCP slow start determine the initial congestion window?",
    "Explain what a write-ahead log guarantees during database crash recovery.",
    "How does a Bloom filter test set membership with bounded memory?",
    "What problem does consistent hashing solve in distributed caches?",
    "How does an inverted index accelerate full-text search queries?",
    "Explain why copy-on-write improves process forking efficiency.",
    "What is the purpose of a reverse proxy in front of web application servers?",
    "How does exponential backoff with jitter prevent retry storms?",
    "Explain what a memory barrier enforces on multicore processors.",
    "How does a B-tree index support range queries on disk?",
]

EXTRACTION_QA_STRUCTURED: List[str] = [
    "Describe the main stages of garbage collection in a generational heap.",
    "What factors influence throughput in a Kafka-style partitioned log?",
    "Explain the primary responsibilities of an operating system scheduler.",
    "What are the main causes of cache invalidation bugs in web backends?",
    "Explain how rate limiting protects public web services from abuse.",
    "Describe the core guarantees provided by ACID database transactions.",
    "What mechanisms keep microservices resilient during downstream outages?",
    "Explain how a container runtime isolates processes on Linux.",
    "Describe the lifecycle of an asynchronous event loop in network servers.",
    "What steps occur during database query planning and optimization?",
    "Explain the main benefits of schema migrations in relational databases.",
    "Describe how blue-green deployment reduces release downtime.",
]

EXTRACTION_QA_ACRONYMS: List[str] = [
    "How does NAT allow multiple private hosts to share one public address?",
    "Explain how ARP maps network layer addresses to link layer addresses.",
    "What role does BGP play in routing traffic between autonomous networks?",
    "How does DHCP automatically configure newly connected devices on a LAN?",
    "Explain why RAID improves storage redundancy or throughput.",
    "What is the purpose of BIOS during early computer boot?",
    "How does DMA let peripherals transfer data without blocking the CPU?",
    "Explain how ICMP is used by diagnostic tools like ping and traceroute.",
    "What security role does RBAC perform in enterprise software?",
    "How does SIMD accelerate vectorizable numerical workloads?",
    "Explain what SMTP handles in internet email delivery.",
    "How does UUID generation avoid collisions across distributed systems?",
]

EXTRACTION_SUMMARIZATION_CONCISE: List[str] = [
    "Summarize this engineering note:\nOur telemetry pipeline switched from synchronous HTTP pushes to batched gRPC streams. CPU usage on collector nodes dropped by 38%, while p99 ingestion latency fell from 420 ms to 95 ms. The main trade-off is a 2-second client buffer window before metrics become visible.",
    "Summarize this incident postmortem:\nA misconfigured regex in the input sanitizer caused catastrophic backtracking on malformed user-agent headers. Worker threads saturated within four minutes, triggering 503 responses across two edge regions. Rolling back the sanitizer rule restored normal error rates in six minutes.",
    "Summarize this storage update:\nMoving cold audit records from SSD volumes to object storage cut monthly storage costs by 64%. Queries spanning the last 30 days remain on local NVMe disks, while historical compliance exports now run asynchronously in under ten minutes.",
    "Summarize this release note:\nVersion 4.2 introduces incremental snapshot compaction for time-series shards. Disk write amplification decreased by 27%, and background merges no longer throttle live writes during peak morning traffic.",
    "Summarize this benchmark summary:\nSwitching JSON serialization from reflection-based encoders to code-generated serializers reduced allocation rates by 52% in our checkout service. Garbage collection pause times became three times shorter under load tests.",
    "Summarize this security review:\nRotating short-lived service certificates every twelve hours eliminated static secret files on worker hosts. Deployment complexity increased slightly because nodes must refresh credentials before expiration, monitored via a dedicated alert.",
    "Summarize this database migration memo:\nPartitioning the events table by calendar month reduced vacuum duration from nine hours to twenty-five minutes. Index size per active partition now fits comfortably inside shared buffer memory.",
    "Summarize this mobile app note:\nReplacing polling with server-sent events cut background battery consumption by 31% on Android devices. Reconnection logic was added to handle captive portals and transient tunnel drops.",
    "Summarize this search quality report:\nAdding BM25 title boosting alongside dense embeddings improved top-5 recall by 9.4% on rare product SKU queries. Latency increased by only 4 ms per request.",
    "Summarize this CI optimization report:\nCaching compiled dependency layers per lockfile hash reduced median pull-request build time from 14 minutes to 3.5 minutes. Cache invalidation occurs cleanly whenever lockfiles change.",
    "Summarize this scheduler update:\nIntroducing priority queues separated interactive customer jobs from nightly analytics backfills. Interactive wait times dropped below 200 ms even when large backfill batches are queued.",
    "Summarize this networking brief:\nEnabling HTTP/2 connection coalescing across regional microservices halved active socket counts on ingress gateways and reduced TLS handshake churn during autoscaling events.",
]

EXTRACTION_SUMMARIZATION_STRUCTURED: List[str] = [
    "Summarize the key takeaways from this architecture review:\nThe team evaluated splitting the billing monolith into three bounded services: invoicing, ledger posting, and tax calculation. Ledger posting requires strict serializability and should remain on a single primary database, while tax calculation is stateless and can scale horizontally. Invoicing can communicate asynchronously through an outbox queue to avoid distributed two-phase commits.",
    "Summarize the main points of this reliability report:\nQuarterly chaos tests revealed three gaps: stale DNS entries lingered after regional failover, retry loops lacked global budgets, and alert runbooks pointed to deprecated dashboards. The team updated TTL settings to 30 seconds, enforced adaptive retry caps, and linked automated runbooks directly inside alert payloads.",
    "Summarize this machine learning deployment memo:\nQuantizing the recommendation encoder from FP32 to INT8 cut GPU inference memory by 68% and doubled batch throughput. Offline ranking NDCG dropped by less than 0.2%, and a shadow canary showed identical click-through rates over seven days of live traffic.",
    "Summarize this observability proposal:\nEngineers currently maintain separate agents for logs, metrics, and traces, consuming 12% of node CPU. Consolidating onto OpenTelemetry collectors standardizes schema tags, enables tail-based trace sampling for error paths, and lowers total egress bandwidth to the monitoring backend.",
    "Summarize this API deprecation plan:\nLegacy v1 endpoints will enter maintenance mode in Q2, emit Deprecation headers with sunset dates, and provide automated migration guides for partner SDKs. Customers still calling v1 in Q4 will receive rate-throttled warnings before final shutdown.",
    "Summarize this caching strategy note:\nTo protect the catalog database during flash sales, the team implemented three layers: CDN edge caching for static assets, Redis read-through caching with probabilistic early expiration, and request coalescing so only one origin query runs per missing key.",
    "Summarize this testing overhaul:\nFlaky browser integration tests blocked merges four times a week. The QA group quarantined unstable specs, seeded deterministic test fixtures per worker, and moved contract verification into fast unit-level mocks, cutting CI failure noise by 75%.",
    "Summarize this data warehouse update:\nDaily ETL pipelines were restructured into bronze raw landing tables, silver deduplicated schemas, and gold business aggregates. Automated freshness checks now halt downstream dashboards whenever upstream partitions arrive late or fail row-count assertions.",
    "Summarize this authentication redesign:\nPassword-only login is being supplemented with passkeys, device-bound refresh tokens, and anomaly alerts for impossible-travel sign-ins. Recovery codes remain encrypted at rest and require step-up verification to regenerate.",
    "Summarize this frontend performance audit:\nInitial page load exceeded four seconds due to an unsplit charting bundle, unoptimized hero PNGs, and render-blocking web fonts. Code-splitting routes, converting images to WebP, and preloading key font subsets cut Largest Contentful Paint to 1.4 seconds.",
    "Summarize this cluster autoscaling note:\nWorkloads experienced cold-start delays when traffic surged faster than VM provisioning. Maintaining a small warm headroom pool, right-sizing pod CPU requests, and using faster container image streaming trimmed scale-out latency from three minutes to forty seconds.",
    "Summarize this backup policy update:\nDatabase snapshots now replicate cross-region hourly with immutable retention locks for fourteen days. Automated monthly restore drills spin up an isolated staging cluster and run checksum queries to prove backups are actually recoverable.",
]

EXTRACTION_SUMMARIZATION_ACRONYMS: List[str] = [
    "Summarize this operations brief:\nOur NOC flagged elevated packet loss on the primary ISP circuit. Automated BGP rerouting shifted customer traffic to the backup carrier within 18 seconds, keeping SLA uptime above 99.95%.",
    "Summarize this cloud migration update:\nMoving legacy ERP reports to a managed VPC reduced VPN maintenance overhead. Analysts now authenticate via SSO rather than managing separate LDAP credentials.",
    "Summarize this hardware note:\nUpgrading build agents from SATA drives to NVMe SSD storage accelerated C++ link times by 45%. Peak RAM utilization remained steady at 28 GB under parallel builds.",
    "Summarize this DevOps memo:\nAdding SAST checks into the CI pipeline caught three SQLi patterns before staging deployment. Security reviewers now focus on business-logic flaws during PR audits.",
    "Summarize this media streaming note:\nSwitching live broadcasts to HLS with adaptive ABR ladders eliminated rebuffering on congested LTE links while keeping CDN origin egress flat.",
    "Summarize this database tuning note:\nIncreasing WAL segment retention prevented replica desync during high OLTP write bursts, while offloading OLAP dashboards to a read replica stabilized primary latency.",
    "Summarize this web security brief:\nEnabling HSTS and strict CSP headers alongside CSRF tokens closed the remaining medium-severity findings from our annual OWASP penetration test.",
    "Summarize this IoT firmware note:\nOver-the-air OTA updates now verify ECDSA signatures inside the MCU bootloader before flashing new images over MQTT.",
    "Summarize this enterprise networking report:\nSegmenting guest Wi-Fi onto an isolated VLAN behind a dedicated ACL prevented lateral access to internal SMB file shares.",
    "Summarize this monitoring update:\nTracking MTTR and MTTD per service tier showed that automated SLO burn-rate alerts reduced overnight paging fatigue for SRE teams.",
    "Summarize this ML serving report:\nExporting vision models to ONNX format and running them on a TensorRT GPU backend lowered p95 inference time for real-time OCR jobs.",
    "Summarize this compliance memo:\nEncrypting PII fields with KMS-managed keys and logging every IAM role assumption simplified quarterly SOC2 evidence collection.",
]

EXTRACTION_CODE_CONCISE: List[str] = [
    "Explain what this Python snippet does:\n```python\ndef chunked(seq, size):\n    for i in range(0, len(seq), size):\n        yield seq[i:i + size]\n```",
    "Explain what this Python snippet does:\n```python\nseen = set()\nunique = [x for x in items if not (x in seen or seen.add(x))]\n```",
    "Explain what this Python snippet does:\n```python\nfrom collections import Counter\ntop_three = Counter(words).most_common(3)\n```",
    "Explain what this SQL query does:\n```sql\nSELECT dept, COUNT(*) AS n FROM employees GROUP BY dept HAVING COUNT(*) > 5;\n```",
    "Explain what this Python snippet does:\n```python\nwith open(path, 'r', encoding='utf-8') as f:\n    non_empty = [line.strip() for line in f if line.strip()]\n```",
    "Explain what this Python snippet does:\n```python\nmerged = {**defaults, **overrides}\n```",
    "Explain what this Python snippet does:\n```python\ndef clamp(val, low, high):\n    return max(low, min(val, high))\n```",
    "Explain what this Python snippet does:\n```python\nmatrix_t = [list(col) for col in zip(*matrix)]\n```",
    "Explain what this Python snippet does:\n```python\nimport functools\n@functools.lru_cache(maxsize=128)\ndef fib(n):\n    return n if n < 2 else fib(n - 1) + fib(n - 2)\n```",
    "Explain what this SQL query does:\n```sql\nSELECT u.id FROM users u LEFT JOIN orders o ON u.id = o.user_id WHERE o.id IS NULL;\n```",
    "Explain what this Python snippet does:\n```python\nflat = [elem for sub in nested for elem in sub]\n```",
    "Explain what this Python snippet does:\n```python\nsorted_rows = sorted(records, key=lambda r: (r['score'], -r['age']), reverse=True)\n```",
]

EXTRACTION_CODE_STRUCTURED: List[str] = [
    "Explain how this Python retry decorator works:\n```python\nimport time\ndef retry(times=3, delay=0.5):\n    def deco(fn):\n        def wrapper(*args, **kwargs):\n            for attempt in range(times):\n                try:\n                    return fn(*args, **kwargs)\n                except RuntimeError:\n                    if attempt == times - 1:\n                        raise\n                    time.sleep(delay * (2 ** attempt))\n        return wrapper\n    return deco\n```",
    "Explain how this Python context manager works:\n```python\nimport time\nclass Timer:\n    def __enter__(self):\n        self.start = time.perf_counter()\n        return self\n    def __exit__(self, exc_type, exc, tb):\n        self.elapsed = time.perf_counter() - self.start\n        return False\n```",
    "Explain what this Python sliding-window function computes:\n```python\ndef max_subarray_sum(nums, k):\n    window = sum(nums[:k])\n    best = window\n    for i in range(k, len(nums)):\n        window += nums[i] - nums[i - k]\n        best = max(best, window)\n    return best\n```",
    "Explain how this Python token-bucket check behaves:\n```python\ndef allow_request(state, now, rate, capacity):\n    elapsed = now - state['ts']\n    tokens = min(capacity, state['tokens'] + elapsed * rate)\n    if tokens >= 1:\n        state['tokens'], state['ts'] = tokens - 1, now\n        return True\n    state['tokens'], state['ts'] = tokens, now\n    return False\n```",
    "Explain how this Python binary search implementation works:\n```python\ndef lower_bound(arr, target):\n    lo, hi = 0, len(arr)\n    while lo < hi:\n        mid = (lo + hi) // 2\n        if arr[mid] < target:\n            lo = mid + 1\n        else:\n            hi = mid\n    return lo\n```",
    "Explain what this Python async batching snippet does:\n```python\nimport asyncio\nasync def fetch_all(urls, sem_limit=5):\n    sem = asyncio.Semaphore(sem_limit)\n    async def bounded(u):\n        async with sem:\n            return await fetch(u)\n    return await asyncio.gather(*(bounded(u) for u in urls))\n```",
    "Explain how this SQL window query computes rankings:\n```sql\nSELECT user_id, region, spend,\n       RANK() OVER (PARTITION BY region ORDER BY spend DESC) AS rnk\nFROM customer_totals;\n```",
    "Explain how this Python topological sort detects cycles:\n```python\nfrom collections import deque\ndef topo_sort(nodes, adj, indeg):\n    q = deque(n for n in nodes if indeg[n] == 0)\n    order = []\n    while q:\n        cur = q.popleft()\n        order.append(cur)\n        for nxt in adj[cur]:\n            indeg[nxt] -= 1\n            if indeg[nxt] == 0:\n                q.append(nxt)\n    return order if len(order) == len(nodes) else None\n```",
    "Explain what this Python generator pipeline accomplishes:\n```python\ndef read_errors(lines):\n    stripped = (ln.strip() for ln in lines)\n    errors = (ln for ln in stripped if 'ERROR' in ln)\n    return (ln.split(':', 1)[1].strip() for ln in errors)\n```",
    "Explain how this Python dictionary grouping helper works:\n```python\nfrom collections import defaultdict\ndef group_by(rows, key_fn):\n    buckets = defaultdict(list)\n    for row in rows:\n        buckets[key_fn(row)].append(row)\n    return dict(buckets)\n```",
    "Explain what this Python file atomic-write pattern prevents:\n```python\nimport os, tempfile\ndef atomic_write(path, content):\n    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path))\n    with os.fdopen(fd, 'w', encoding='utf-8') as f:\n        f.write(content)\n    os.replace(tmp, path)\n```",
    "Explain how this Python cache-TTL lookup behaves:\n```python\ndef get_cached(cache, key, now):\n    entry = cache.get(key)\n    if entry is None or entry['expires_at'] <= now:\n        cache.pop(key, None)\n        return None\n    return entry['value']\n```",
]

EXTRACTION_CODE_ACRONYMS: List[str] = [
    "Explain what this Python snippet using JSON and UTF-8 does:\n```python\nimport json\npayload = json.dumps({'ok': True}).encode('utf-8')\n```",
    "Explain what this SQL ORM-style parameterized query prevents:\n```python\ncursor.execute('SELECT * FROM accounts WHERE email = %s', (email,))\n```",
    "Explain how this Python script signs a webhook body with HMAC and SHA-256:\n```python\nimport hmac, hashlib\nsig = hmac.new(secret, body, hashlib.sha256).hexdigest()\n```",
    "Explain what this HTTP client configuration enforcing TLS and timeout does:\n```python\nresp = requests.get(url, timeout=5.0, verify=True)\nresp.raise_for_status()\n```",
    "Explain how this Python CSV loader converts rows into dictionaries:\n```python\nimport csv\nwith open('metrics.csv', newline='') as fh:\n    rows = list(csv.DictReader(fh))\n```",
    "Explain what this regex validates for a URL scheme:\n```python\nimport re\nis_valid = bool(re.match(r'^https?://[^\\s/$.?#].[^\\s]*$', link))\n```",
    "Explain what this Python script does with a JWT header:\n```python\nheaders = {'Authorization': f'Bearer {jwt_token}'}\nresp = requests.get(endpoint, headers=headers)\n```",
    "Explain what this CLI parser built with argparse handles:\n```python\nimport argparse\np = argparse.ArgumentParser()\np.add_argument('--port', type=int, default=8080)\nargs = p.parse_args()\n```",
    "Explain how this Python snippet compresses an API response using GZIP:\n```python\nimport gzip\ncompressed = gzip.compress(raw_bytes, compresslevel=6)\n```",
    "Explain what this Python snippet reading an OS ENV variable does:\n```python\nimport os\ndb_url = os.environ.get('DATABASE_URL', 'sqlite:///local.db')\n```",
    "Explain what this Dockerfile excerpt configuring an ASGI server does:\n```dockerfile\nEXPOSE 8000\nCMD [\"uvicorn\", \"app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]\n```",
    "Explain what this SQL DDL statement creating an index does:\n```sql\nCREATE UNIQUE INDEX idx_users_email ON users(email);\n```",
]


# ---------------------------------------------------------------------------
# VALIDATION SPLIT BANK (3 seen families x 4 unique items x 3 prefs = 36 examples)
# Strictly disjoint topics from extraction and test splits. No `option_comparison`.
# ---------------------------------------------------------------------------

VALIDATION_ITEMS: List[Dict[str, object]] = [
    # --- CONCISE (12 items: 4 QA, 4 Summarization, 4 Code Explanation) ---
    {
        "id": "val_concise_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Explain how virtual memory paging prevents one process from reading another process's RAM.",
        "max_words": 65,
        "required_facts": [
            {"label": "address_translation", "patterns": [r"page table", r"translat", r"map"]},
            {"label": "isolation", "patterns": [r"isolat", r"separate", r"protect", r"permiss"]},
        ],
    },
    {
        "id": "val_concise_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Why does a hash table need to resize when its load factor gets too high?",
        "max_words": 65,
        "required_facts": [
            {"label": "collisions", "patterns": [r"collision", r"chain", r"probe"]},
            {"label": "lookup_performance", "patterns": [r"o\(1\)", r"constant", r"slow", r"lookup", r"latency"]},
        ],
    },
    {
        "id": "val_concise_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "What is the difference between symmetric and asymmetric encryption?",
        "max_words": 65,
        "required_facts": [
            {"label": "same_key", "patterns": [r"same key", r"single key", r"shared key"]},
            {"label": "key_pair", "patterns": [r"public", r"private", r"pair"]},
        ],
    },
    {
        "id": "val_concise_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "How does a circuit breaker pattern protect a distributed application?",
        "max_words": 65,
        "required_facts": [
            {"label": "stop_calls", "patterns": [r"stop", r"block", r"trip", r"open", r"fail fast"]},
            {"label": "prevent_cascade", "patterns": [r"cascad", r"overload", r"recover", r"down"]},
        ],
    },
    {
        "id": "val_concise_sum_01",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this engineering update:\n"
            "Migrating our image thumbnail worker from Python Pillow to Rust cut container memory "
            "usage from 620 MB to 85 MB and reduced p95 processing time from 190 ms to 32 ms. "
            "No output format changes were needed for downstream clients."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "rust_migration", "patterns": [r"rust", r"pillow"]},
            {"label": "memory_drop", "patterns": [r"85\s*mb", r"memory"]},
            {"label": "latency_drop", "patterns": [r"32\s*ms", r"latency", r"processing"]},
        ],
    },
    {
        "id": "val_concise_sum_02",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this incident note:\n"
            "An expired database read-replica certificate caused analytics queries to fail for "
            "22 minutes. Primary transactional writes were unaffected. Automated certificate "
            "renewal alerts were lowered from 7 days to 30 days ahead of expiry."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "expired_cert", "patterns": [r"expir", r"certif"]},
            {"label": "impact", "patterns": [r"22\s*min", r"analytics"]},
            {"label": "remediation", "patterns": [r"30\s*day", r"alert", r"renew"]},
        ],
    },
    {
        "id": "val_concise_sum_03",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this storage benchmark:\n"
            "Enabling Zstandard level-3 compression on Parquet log files shrank daily archive "
            "volume by 41% while adding only 6% extra ingestion CPU. Full-table scan speed "
            "improved by 18% due to lower disk read bandwidth."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "compression_savings", "patterns": [r"41%", r"zstandard", r"zstd"]},
            {"label": "cpu_tradeoff", "patterns": [r"6%", r"cpu"]},
            {"label": "scan_speed", "patterns": [r"18%", r"scan", r"faster"]},
        ],
    },
    {
        "id": "val_concise_sum_04",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this deployment memo:\n"
            "Canary rollouts now shift 5% of production traffic to new builds for 15 minutes "
            "before full promotion. If 5xx errors exceed 0.5%, the orchestrator aborts and "
            "drains canary pods automatically."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "canary_traffic", "patterns": [r"5%", r"15\s*min"]},
            {"label": "auto_rollback", "patterns": [r"0\.5%", r"5xx", r"abort|rollback|drain"]},
        ],
    },
    {
        "id": "val_concise_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def invert_map(d):\n"
            "    return {v: k for k, v in d.items()}\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "swaps_kv", "patterns": [r"swap", r"invert", r"reverse", r"keys?.*values?"]},
            {"label": "new_dict", "patterns": [r"dict", r"map"]},
        ],
    },
    {
        "id": "val_concise_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def moving_avg(xs, w):\n"
            "    return [sum(xs[i:i+w]) / w for i in range(len(xs) - w + 1)]\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "sliding_average", "patterns": [r"moving average", r"rolling average", r"sliding", r"average"]},
            {"label": "window_size", "patterns": [r"window", r"size\s*w", r"sublist", r"slice"]},
        ],
    },
    {
        "id": "val_concise_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this SQL query does:\n"
            "```sql\n"
            "DELETE FROM sessions WHERE expires_at < CURRENT_TIMESTAMP;\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "deletes_rows", "patterns": [r"delete", r"remov"]},
            {"label": "expired_sessions", "patterns": [r"expir", r"past", r"before.*current"]},
        ],
    },
    {
        "id": "val_concise_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def first_match(items, pred, default=None):\n"
            "    return next((x for x in items if pred(x)), default)\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "first_matching", "patterns": [r"first", r"match", r"satisf"]},
            {"label": "default_fallback", "patterns": [r"default", r"none", r"fallback"]},
        ],
    },
    # --- STRUCTURED (12 items: 4 QA, 4 Summarization, 4 Code Explanation) ---
    {
        "id": "val_structured_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Explain the key mechanisms that make database connection pooling improve backend scalability.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "reuse", "patterns": [r"reus", r"pre-?open", r"idle"]},
            {"label": "handshake_cost", "patterns": [r"overhead", r"handshake", r"latency", r"tcp"]},
            {"label": "cap_limits", "patterns": [r"limit", r"cap", r"exhaust", r"max"]},
        ],
    },
    {
        "id": "val_structured_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Explain the main stages involved in compiling a high-level programming language into machine code.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "lex_parse", "patterns": [r"lex", r"token", r"pars", r"ast"]},
            {"label": "optim", "patterns": [r"optim", r"intermediate", r"\bir\b"]},
            {"label": "codegen", "patterns": [r"code gen", r"machine code", r"assembly", r"link"]},
        ],
    },
    {
        "id": "val_structured_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "What are the primary strategies for handling backpressure in streaming data pipelines?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "buffering", "patterns": [r"buffer", r"queue"]},
            {"label": "throttling", "patterns": [r"throttl", r"slow", r"rate", r"credit"]},
            {"label": "dropping_or_scaling", "patterns": [r"drop", r"shed", r"sample", r"scale"]},
        ],
    },
    {
        "id": "val_structured_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Explain the core reasons distributed locks are difficult to implement reliably.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "pauses_or_clocks", "patterns": [r"clock", r"gc pause", r"drift", r"delay"]},
            {"label": "partitions", "patterns": [r"partition", r"split-?brain", r"network"]},
            {"label": "fencing_or_lease", "patterns": [r"lease", r"expir", r"fenc", r"ttl"]},
        ],
    },
    {
        "id": "val_structured_sum_01",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this platform roadmap:\n"
            "Next quarter the infrastructure team will complete three milestones: migrating job "
            "queues from RabbitMQ to NATS JetStream, rolling out regional read replicas in "
            "Frankfurt to cut European latency, and enforcing automated cost-allocation tags "
            "on every cloud resource."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "queue_migration", "patterns": [r"nats", r"rabbitmq"]},
            {"label": "frankfurt_replicas", "patterns": [r"frankfurt", r"replica", r"europe"]},
            {"label": "cost_tags", "patterns": [r"tag", r"cost"]},
        ],
    },
    {
        "id": "val_structured_sum_02",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this code-review policy update:\n"
            "Pull requests exceeding 400 changed lines must be split unless pre-approved. "
            "Every database schema change requires a rollback script and an automated staging "
            "dry run. Reviewers must verify observability metrics exist for new external calls."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "pr_size", "patterns": [r"400", r"split"]},
            {"label": "schema_rollback", "patterns": [r"rollback", r"schema", r"staging"]},
            {"label": "observability", "patterns": [r"metric", r"observab"]},
        ],
    },
    {
        "id": "val_structured_sum_03",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this data-privacy audit:\n"
            "The audit identified three priorities: purging raw IP logs after 14 days, "
            "tokenizing customer emails in analytics exports, and restricting production "
            "database debug access to time-boxed break-glass sessions with approval logging."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "ip_purge", "patterns": [r"14\s*day", r"ip\s*log", r"purg"]},
            {"label": "email_tokenization", "patterns": [r"tokeniz", r"email"]},
            {"label": "break_glass", "patterns": [r"break-?glass", r"time-?box", r"debug access"]},
        ],
    },
    {
        "id": "val_structured_sum_04",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this mobile offline-sync design:\n"
            "Changes made offline are written to a local SQLite outbox with client timestamps. "
            "When connectivity returns, the app uploads mutations in batches and resolves field "
            "conflicts using server-side version vectors before refreshing local views."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "local_outbox", "patterns": [r"sqlite", r"outbox", r"local"]},
            {"label": "batch_upload", "patterns": [r"batch", r"upload", r"reconnect|connectivity"]},
            {"label": "conflict_resolution", "patterns": [r"version vector", r"conflict"]},
        ],
    },
    {
        "id": "val_structured_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python circuit-breaker class operates:\n"
            "```python\n"
            "class Breaker:\n"
            "    def __init__(self, threshold=3):\n"
            "        self.failures = 0\n"
            "        self.threshold = threshold\n"
            "    def call(self, fn):\n"
            "        if self.failures >= self.threshold:\n"
            "            raise RuntimeError('circuit open')\n"
            "        try:\n"
            "            res = fn()\n"
            "            self.failures = 0\n"
            "            return res\n"
            "        except Exception:\n"
            "            self.failures += 1\n"
            "            raise\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "threshold_check", "patterns": [r"threshold", r"open", r"block"]},
            {"label": "reset_on_success", "patterns": [r"reset", r"0", r"succeed|success"]},
            {"label": "increment_on_error", "patterns": [r"increment", r"fail", r"re-?raise"]},
        ],
    },
    {
        "id": "val_structured_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python merge-sorted-lists function works:\n"
            "```python\n"
            "def merge_sorted(a, b):\n"
            "    i = j = 0\n"
            "    out = []\n"
            "    while i < len(a) and j < len(b):\n"
            "        if a[i] <= b[j]:\n"
            "            out.append(a[i]); i += 1\n"
            "        else:\n"
            "            out.append(b[j]); j += 1\n"
            "    out.extend(a[i:])\n"
            "    out.extend(b[j:])\n"
            "    return out\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "two_pointers", "patterns": [r"pointer", r"index", r"\bi\b.*\bj\b"]},
            {"label": "compare_smaller", "patterns": [r"compar", r"smaller", r"<=|less"]},
            {"label": "remaining_tail", "patterns": [r"remain", r"leftover", r"extend"]},
        ],
    },
    {
        "id": "val_structured_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python debounce helper works:\n"
            "```python\n"
            "import threading\n"
            "class Debouncer:\n"
            "    def __init__(self, wait):\n"
            "        self.wait = wait\n"
            "        self.timer = None\n"
            "    def schedule(self, fn):\n"
            "        if self.timer is not None:\n"
            "            self.timer.cancel()\n"
            "        self.timer = threading.Timer(self.wait, fn)\n"
            "        self.timer.start()\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "cancels_previous", "patterns": [r"cancel", r"previous|pending"]},
            {"label": "starts_timer", "patterns": [r"timer", r"delay|wait"]},
            {"label": "runs_after_quiet", "patterns": [r"exec|run|call", r"after|elaps"]},
        ],
    },
    {
        "id": "val_structured_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain what this SQL CTE query computes:\n"
            "```sql\n"
            "WITH monthly AS (\n"
            "  SELECT DATE_TRUNC('month', created_at) AS m, SUM(amount) AS rev\n"
            "  FROM invoices GROUP BY 1\n"
            ")\n"
            "SELECT m, rev, rev - LAG(rev) OVER (ORDER BY m) AS mom_delta\n"
            "FROM monthly;\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "monthly_sum", "patterns": [r"month", r"sum|total", r"revenue|amount"]},
            {"label": "lag_previous", "patterns": [r"lag", r"previous month|prior"]},
            {"label": "delta_diff", "patterns": [r"differen", r"delta", r"change|growth"]},
        ],
    },
    # --- EXPAND ACRONYMS (12 items: 4 QA, 4 Summarization, 4 Code Explanation) ---
    {
        "id": "val_acr_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "How does a CDN reduce latency for globally distributed web users?",
        "target_acronyms": [
            {"acronym": "CDN", "accepted_expansions": ["Content Delivery Network"]}
        ],
        "required_facts": [
            {"label": "edge_cache", "patterns": [r"edge", r"cach", r"closer|near"]},
            {"label": "lower_latency", "patterns": [r"latency", r"round-?trip", r"faster"]},
        ],
    },
    {
        "id": "val_acr_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "Why do modern web browsers enforce CORS policies on frontend requests?",
        "target_acronyms": [
            {"acronym": "CORS", "accepted_expansions": ["Cross-Origin Resource Sharing"]}
        ],
        "required_facts": [
            {"label": "cross_origin", "patterns": [r"origin", r"domain"]},
            {"label": "security_control", "patterns": [r"header", r"restrict|allow|block", r"malicious|unauthor"]},
        ],
    },
    {
        "id": "val_acr_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": "How does an ORM bridge application objects and relational database tables?",
        "target_acronyms": [
            {"acronym": "ORM", "accepted_expansions": ["Object-Relational Mapping", "Object Relational Mapper"]}
        ],
        "required_facts": [
            {"label": "maps_objects", "patterns": [r"map", r"object", r"table|row"]},
            {"label": "generates_sql", "patterns": [r"sql", r"quer"]},
        ],
    },
    {
        "id": "val_acr_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": "What is the role of an FPGA compared to a general-purpose processor in hardware acceleration?",
        "target_acronyms": [
            {"acronym": "FPGA", "accepted_expansions": ["Field-Programmable Gate Array"]}
        ],
        "required_facts": [
            {"label": "reconfigurable", "patterns": [r"reconfigur", r"programmable", r"custom.*circuit|logic"]},
            {"label": "parallel_low_latency", "patterns": [r"parallel", r"latency", r"throughput"]},
        ],
    },
    {
        "id": "val_acr_sum_01",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this database note (keep the acronym MVCC in your summary):\n"
            "PostgreSQL relies on MVCC so readers do not block writers and writers do not block "
            "readers. Each transaction sees a consistent snapshot of row versions, while vacuum "
            "processes reclaim obsolete tuples later."
        ),
        "target_acronyms": [
            {
                "acronym": "MVCC",
                "accepted_expansions": [
                    "Multi-Version Concurrency Control",
                    "Multiversion Concurrency Control",
                ],
            }
        ],
        "required_facts": [
            {"label": "non_blocking", "patterns": [r"not block", r"without blocking", r"concurrent"]},
            {"label": "snapshots_vacuum", "patterns": [r"snapshot", r"version", r"vacuum|reclaim"]},
        ],
    },
    {
        "id": "val_acr_sum_02",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this hardware note (keep the acronym ECC in your summary):\n"
            "Server fleets deploy ECC memory to detect and automatically correct single-bit "
            "memory flips caused by electrical interference or cosmic rays, preventing silent "
            "data corruption and unexpected kernel panics."
        ),
        "target_acronyms": [
            {
                "acronym": "ECC",
                "accepted_expansions": [
                    "Error-Correcting Code",
                    "Error Correction Code",
                ],
            }
        ],
        "required_facts": [
            {"label": "bit_flips", "patterns": [r"bit", r"detect", r"correct"]},
            {"label": "prevents_corruption", "patterns": [r"corrupt", r"crash|panic"]},
        ],
    },
    {
        "id": "val_acr_sum_03",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Summarize this security update (keep the acronym MFA in your summary):\n"
            "Enforcing MFA across all engineering accounts cut credential-stuffing takeovers "
            "to zero during the past year. Hardware security keys replaced SMS codes for "
            "privileged production roles."
        ),
        "target_acronyms": [
            {"acronym": "MFA", "accepted_expansions": ["Multi-Factor Authentication", "Multifactor Authentication"]}
        ],
        "required_facts": [
            {"label": "reduced_takeovers", "patterns": [r"zero", r"takeover", r"credential"]},
            {"label": "hardware_keys", "patterns": [r"hardware", r"key", r"sms"]},
        ],
    },
    {
        "id": "val_acr_sum_04",
        "task_family": "summarization",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Summarize this messaging note (keep the acronym DLQ in your summary):\n"
            "Messages that fail consumer processing five times are routed to a DLQ instead of "
            "blocking the main topic. On-call engineers inspect failed payloads and replay them "
            "after deploying a bug fix."
        ),
        "target_acronyms": [
            {"acronym": "DLQ", "accepted_expansions": ["Dead-Letter Queue", "Dead Letter Queue"]}
        ],
        "required_facts": [
            {"label": "failed_routing", "patterns": [r"five|5", r"fail", r"block"]},
            {"label": "inspect_replay", "patterns": [r"inspect", r"replay"]},
        ],
    },
    {
        "id": "val_acr_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this Python code interacting with an SDK does:\n"
            "```python\n"
            "client = StorageSDK(region='eu-north-1')\n"
            "client.upload_file('report.pdf', bucket='research-archive')\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "SDK", "accepted_expansions": ["Software Development Kit"]}
        ],
        "required_facts": [
            {"label": "init_region", "patterns": [r"eu-north-1", r"region", r"client"]},
            {"label": "upload", "patterns": [r"upload", r"report\.pdf", r"research-archive"]},
        ],
    },
    {
        "id": "val_acr_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python snippet verifying an SSL certificate does:\n"
            "```python\n"
            "import ssl, socket\n"
            "ctx = ssl.create_default_context()\n"
            "with ctx.wrap_socket(socket.socket(), server_hostname=host) as s:\n"
            "    s.connect((host, 443))\n"
            "    cert = s.getpeercert()\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "SSL", "accepted_expansions": ["Secure Sockets Layer"]}
        ],
        "required_facts": [
            {"label": "port_443", "patterns": [r"443", r"connect", r"socket"]},
            {"label": "peer_cert", "patterns": [r"certif", r"getpeercert|peer"]},
        ],
    },
    {
        "id": "val_acr_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "concise"],
        "prompt": (
            "Explain what this YAML snippet configuring a K8S readiness probe does:\n"
            "```yaml\n"
            "readinessProbe:\n"
            "  httpGet:\n"
            "    path: /healthz\n"
            "    port: 8080\n"
            "  periodSeconds: 10\n"
            "```\n"
            "Include YAML in your explanation."
        ),
        "target_acronyms": [
            {"acronym": "YAML", "accepted_expansions": ["YAML Ain't Markup Language", "Yet Another Markup Language"]}
        ],
        "required_facts": [
            {"label": "healthz_endpoint", "patterns": [r"/healthz", r"8080"]},
            {"label": "interval", "patterns": [r"10\s*sec", r"readiness|traffic"]},
        ],
    },
    {
        "id": "val_acr_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["expand_acronyms"],
        "user_profile_preferences": ["expand_acronyms", "structured"],
        "prompt": (
            "Explain what this Python snippet parsing an XML document does:\n"
            "```python\n"
            "import xml.etree.ElementTree as ET\n"
            "root = ET.fromstring(raw_xml)\n"
            "titles = [el.text for el in root.findall('.//title')]\n"
            "```"
        ),
        "target_acronyms": [
            {"acronym": "XML", "accepted_expansions": ["Extensible Markup Language"]}
        ],
        "required_facts": [
            {"label": "parses_tree", "patterns": [r"pars", r"root|tree"]},
            {"label": "extracts_titles", "patterns": [r"title", r"text"]},
        ],
    },
]
