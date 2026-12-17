"""40 single-preference `concise` test items (4 task families x 10 unique questions).

Includes 10 held-out OOD `option_comparison` questions (`is_ood_task_family=True`).
"""

from __future__ import annotations

from typing import Dict, List

TEST_CONCISE_ITEMS: List[Dict[str, object]] = [
    # --- technical_qa (10) ---
    {
        "id": "ts_concise_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured", "expand_acronyms"],
        "prompt": "How does a load balancer distribute incoming requests across backend servers?",
        "max_words": 65,
        "required_facts": [
            {"label": "distributes_traffic", "patterns": [r"distribut", r"rout", r"forward", r"spread"]},
            {"label": "algorithm_or_health", "patterns": [r"round-?robin", r"least", r"health", r"algorithm|policy"]},
        ],
    },
    {
        "id": "ts_concise_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Why does adding an index speed up database reads but slow down writes?",
        "max_words": 65,
        "required_facts": [
            {"label": "faster_lookup", "patterns": [r"read|lookup|search|query", r"fast|avoid.*scan"]},
            {"label": "write_maintenance", "patterns": [r"write|insert|update", r"maintain|update.*index|overhead"]},
        ],
    },
    {
        "id": "ts_concise_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "What is a race condition in concurrent programming?",
        "max_words": 65,
        "required_facts": [
            {"label": "shared_state", "patterns": [r"shared", r"thread|process|concurrent"]},
            {"label": "timing_dependence", "patterns": [r"timing", r"order", r"unpredict|corrupt|inconsist"]},
        ],
    },
    {
        "id": "ts_concise_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "How does password salting protect stored credentials against rainbow table attacks?",
        "max_words": 65,
        "required_facts": [
            {"label": "random_salt", "patterns": [r"random", r"unique", r"append|add|combin"]},
            {"label": "different_hashes", "patterns": [r"different hash", r"precomput", r"rainbow"]},
        ],
    },
    {
        "id": "ts_concise_qa_05",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "What is the purpose of a message queue between a web frontend and background workers?",
        "max_words": 65,
        "required_facts": [
            {"label": "decoupling", "patterns": [r"decoupl", r"asynchron", r"buffer"]},
            {"label": "smooth_load", "patterns": [r"spike", r"burst", r"worker", r"backpressure|independ"]},
        ],
    },
    {
        "id": "ts_concise_qa_06",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Why does a deadlock occur when two threads acquire multiple locks?",
        "max_words": 65,
        "required_facts": [
            {"label": "mutual_wait", "patterns": [r"wait", r"hold", r"circular|each other"]},
            {"label": "no_progress", "patterns": [r"block", r"forever|indefinit|stuck|cannot proceed"]},
        ],
    },
    {
        "id": "ts_concise_qa_07",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "How does database sharding allow a data store to scale horizontally?",
        "max_words": 65,
        "required_facts": [
            {"label": "partitioning", "patterns": [r"split", r"partition", r"subset", r"shard"]},
            {"label": "multiple_nodes", "patterns": [r"multiple server", r"node", r"machine", r"horizontal"]},
        ],
    },
    {
        "id": "ts_concise_qa_08",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "What does idempotency mean for a payment processing endpoint?",
        "max_words": 65,
        "required_facts": [
            {"label": "repeated_calls", "patterns": [r"repeat", r"multiple time", r"retry|same request"]},
            {"label": "single_effect", "patterns": [r"once", r"same result", r"duplicate charge|double"]},
        ],
    },
    {
        "id": "ts_concise_qa_09",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "How does memoization accelerate recursive dynamic programming algorithms?",
        "max_words": 65,
        "required_facts": [
            {"label": "caches_subproblems", "patterns": [r"cach", r"stor", r"save", r"subproblem"]},
            {"label": "avoids_recompute", "patterns": [r"recomput", r"redundant", r"recalculat|repeat"]},
        ],
    },
    {
        "id": "ts_concise_qa_10",
        "task_family": "technical_qa",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Why do distributed consensus protocols like Raft require a majority quorum?",
        "max_words": 65,
        "required_facts": [
            {"label": "quorum_overlap", "patterns": [r"majorit", r"quorum", r"overlap"]},
            {"label": "split_brain", "patterns": [r"split-?brain", r"single leader", r"conflict", r"consisten"]},
        ],
    },
    # --- summarization (10) ---
    {
        "id": "ts_concise_sum_01",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this infrastructure report:\n"
            "Upgrading our web tier to HTTP/3 over QUIC lowered mobile checkout page load times "
            "by 24% on high-loss cellular networks. Server CPU rose by 5% due to user-space "
            "packet encryption, which stayed well inside spare capacity."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "http3_quic", "patterns": [r"http/3", r"quic"]},
            {"label": "latency_gain", "patterns": [r"24%", r"mobile|cellular"]},
            {"label": "cpu_cost", "patterns": [r"5%", r"cpu"]},
        ],
    },
    {
        "id": "ts_concise_sum_02",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this postmortem:\n"
            "A memory leak in the PDF export worker grew resident memory by 120 MB per hour until "
            "Linux OOM-killed containers across three availability zones. Pinning the rendering "
            "library to version 2.11 and adding a per-worker memory recycle cap resolved the outage."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "memory_leak", "patterns": [r"leak", r"oom", r"pdf"]},
            {"label": "fix", "patterns": [r"2\.11", r"pin", r"cap|recycl"]},
        ],
    },
    {
        "id": "ts_concise_sum_03",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this analytics memo:\n"
            "Materializing hourly funnel rollups reduced dashboard query execution time from "
            "18 seconds to 650 milliseconds. Storage footprint grew by 12 GB per month, saving "
            "roughly $1,400 monthly in warehouse compute credits."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "rollup_speedup", "patterns": [r"650\s*m", r"18\s*sec", r"rollup|materializ"]},
            {"label": "cost_vs_storage", "patterns": [r"12\s*gb", r"1,400|1400|credit|saving"]},
        ],
    },
    {
        "id": "ts_concise_sum_04",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this security update:\n"
            "Switching webhook verification from shared static secrets to asymmetric Ed25519 "
            "signatures allowed partner key rotation without coordinating simultaneous downtime. "
            "Legacy HMAC support will remain active for 60 days during migration."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "ed25519", "patterns": [r"ed25519", r"asymmetric"]},
            {"label": "zero_downtime_rotation", "patterns": [r"rotat", r"downtime"]},
            {"label": "migration_window", "patterns": [r"60\s*day", r"hmac"]},
        ],
    },
    {
        "id": "ts_concise_sum_05",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this search team note:\n"
            "Pruning stop-word bigrams and switching to 16-bit quantized passage vectors shrank "
            "the RAM index from 94 GB to 31 GB. Recall@10 changed from 0.884 to 0.881, allowing "
            "the cluster to run on half as many memory-optimized nodes."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "ram_cut", "patterns": [r"31\s*gb", r"94\s*gb", r"quantiz"]},
            {"label": "recall_retained", "patterns": [r"0\.881|recall", r"half|node"]},
        ],
    },
    {
        "id": "ts_concise_sum_06",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this build-system report:\n"
            "Enabling remote Bazel action caching across developer laptops and CI runners cut "
            "incremental C++ rebuild times by 71%. Cache hit rates stabilized at 86% after "
            "normalizing compiler environment paths."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "bazel_cache", "patterns": [r"bazel", r"remote.*cach"]},
            {"label": "rebuild_speedup", "patterns": [r"71%", r"86%"]},
        ],
    },
    {
        "id": "ts_concise_sum_07",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this database maintenance log:\n"
            "Replacing a 32-bit integer primary key with a 64-bit bigint on the ledger table "
            "completed online with zero write downtime using shadow-table backfill and logical "
            "replication cutover. The table was at 78% key exhaustion before the change."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "bigint_migration", "patterns": [r"64-?bit|bigint", r"32-?bit|exhaust"]},
            {"label": "online_cutover", "patterns": [r"zero.*downtime|online", r"shadow|replication"]},
        ],
    },
    {
        "id": "ts_concise_sum_08",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this ML training memo:\n"
            "Using gradient checkpointing and FlashAttention-2 let us double sequence length "
            "from 4K to 8K tokens on the same 40 GB GPUs. Step wall-clock time increased by "
            "only 9% while validation perplexity improved by 0.4 points."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "context_doubled", "patterns": [r"8k|8,000|double", r"flashattention|checkpoint"]},
            {"label": "tradeoff", "patterns": [r"9%", r"0\.4|perplexity"]},
        ],
    },
    {
        "id": "ts_concise_sum_09",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Summarize this fleet telemetry report:\n"
            "Switching edge IoT gateways from JSON payloads to Protocol Buffers reduced cellular "
            "data bills by 58% across 40,000 field units. Schema versioning is now enforced "
            "automatically in CI to prevent breaking older firmware."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "protobuf_savings", "patterns": [r"protocol buffer|protobuf", r"58%"]},
            {"label": "schema_ci", "patterns": [r"schema", r"firmware|ci"]},
        ],
    },
    {
        "id": "ts_concise_sum_10",
        "task_family": "summarization",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Summarize this reliability update:\n"
            "Introducing hedged read requests to secondary storage replicas cut p99 read tail "
            "latency from 310 ms to 74 ms. Secondary read traffic rose by just 3% because hedges "
            "only trigger when primary reads exceed 40 ms."
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "hedged_reads", "patterns": [r"hedg", r"74\s*ms", r"310\s*ms"]},
            {"label": "low_overhead", "patterns": [r"3%", r"40\s*ms"]},
        ],
    },
    # --- code_explanation (10) ---
    {
        "id": "ts_concise_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def normalize(xs):\n"
            "    total = sum(xs)\n"
            "    return [x / total for x in xs] if total else [0.0] * len(xs)\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "scales_to_one", "patterns": [r"divid", r"sum", r"normaliz|proportion|1"]},
            {"label": "zero_guard", "patterns": [r"zero|0\.0", r"empty|total"]},
        ],
    },
    {
        "id": "ts_concise_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def is_palindrome(s):\n"
            "    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())\n"
            "    return cleaned == cleaned[::-1]\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "alnum_lowercase", "patterns": [r"alphanumeric|letter|punctuat", r"lower"]},
            {"label": "reverse_check", "patterns": [r"revers", r"palindrome"]},
        ],
    },
    {
        "id": "ts_concise_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this SQL query does:\n"
            "```sql\n"
            "SELECT product_id, AVG(rating) AS avg_r\n"
            "FROM reviews\n"
            "GROUP BY product_id\n"
            "ORDER BY avg_r DESC\n"
            "LIMIT 5;\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "avg_rating", "patterns": [r"average|avg", r"rating", r"product"]},
            {"label": "top_five", "patterns": [r"top\s*5|five|highest"]},
        ],
    },
    {
        "id": "ts_concise_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def safe_get(obj, *keys, default=None):\n"
            "    for k in keys:\n"
            "        if not isinstance(obj, dict) or k not in obj:\n"
            "            return default\n"
            "        obj = obj[k]\n"
            "    return obj\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "nested_lookup", "patterns": [r"nested", r"dict", r"key"]},
            {"label": "default_on_missing", "patterns": [r"default", r"missing|not found|none"]},
        ],
    },
    {
        "id": "ts_concise_code_05",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def pairwise_diffs(nums):\n"
            "    return [b - a for a, b in zip(nums, nums[1:])]\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "adjacent_diffs", "patterns": [r"differen", r"adjacent|consecutive|neighbor"]},
            {"label": "zip_shift", "patterns": [r"pair|zip|next"]},
        ],
    },
    {
        "id": "ts_concise_code_06",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "from collections import deque\n"
            "def tail(lines, n=10):\n"
            "    return list(deque(lines, maxlen=n))\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "last_n_lines", "patterns": [r"last\s*n|final|tail"]},
            {"label": "bounded_memory", "patterns": [r"deque|maxlen", r"memory|bounded|10"]},
        ],
    },
    {
        "id": "ts_concise_code_07",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this SQL query does:\n"
            "```sql\n"
            "UPDATE inventory\n"
            "SET stock = stock - 1\n"
            "WHERE sku = 'A100' AND stock > 0;\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "decrements_stock", "patterns": [r"decrement|reduc|subtract|1", r"a100"]},
            {"label": "prevents_negative", "patterns": [r"negative|greater than 0|stock > 0|available"]},
        ],
    },
    {
        "id": "ts_concise_code_08",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def partition(items, pred):\n"
            "    yes, no = [], []\n"
            "    for x in items:\n"
            "        (yes if pred(x) else no).append(x)\n"
            "    return yes, no\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "splits_two_lists", "patterns": [r"split|divid|partition", r"two list"]},
            {"label": "predicate_condition", "patterns": [r"predicat|condition|true|false"]},
        ],
    },
    {
        "id": "ts_concise_code_09",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def run_length_encode(seq):\n"
            "    from itertools import groupby\n"
            "    return [(k, sum(1 for _ in g)) for k, g in groupby(seq)]\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "consecutive_runs", "patterns": [r"consecutive|run-?length|adjacent", r"group"]},
            {"label": "value_count_pairs", "patterns": [r"tuple|pair", r"count"]},
        ],
    },
    {
        "id": "ts_concise_code_10",
        "task_family": "code_explanation",
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": (
            "Explain what this Python snippet does:\n"
            "```python\n"
            "def deep_copy_json(obj):\n"
            "    import json\n"
            "    return json.loads(json.dumps(obj))\n"
            "```"
        ),
        "max_words": 65,
        "required_facts": [
            {"label": "deep_copy", "patterns": [r"deep copy|clone|independent"]},
            {"label": "serialize_roundtrip", "patterns": [r"serializ|json", r"dumps|loads|pars"]},
        ],
    },
    # --- option_comparison (10 — HELD-OUT OOD TASK FAMILY) ---
    {
        "id": "ts_concise_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare PostgreSQL and MongoDB for storing structured financial transactions.",
        "max_words": 65,
        "required_facts": [
            {"label": "postgres_acid", "patterns": [r"postgres", r"acid|schema|relation|transact"]},
            {"label": "mongo_doc", "patterns": [r"mongo", r"document|flexible|nosql"]},
        ],
    },
    {
        "id": "ts_concise_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare WebSockets and Server-Sent Events for delivering live stock price updates to a browser.",
        "max_words": 65,
        "required_facts": [
            {"label": "websocket_bidir", "patterns": [r"websocket", r"bi-?directional|two-?way|full-?duplex"]},
            {"label": "sse_unidir", "patterns": [r"server-?sent|sse", r"one-?way|uni-?directional|http"]},
        ],
    },
    {
        "id": "ts_concise_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare vertical scaling and horizontal scaling for a stateless web service.",
        "max_words": 65,
        "required_facts": [
            {"label": "vertical", "patterns": [r"vertical", r"cpu|ram|bigger|single.*machine|limit"]},
            {"label": "horizontal", "patterns": [r"horizontal", r"more.*server|node|instance|load balanc"]},
        ],
    },
    {
        "id": "ts_concise_cmp_04",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare Redis and Memcached as an in-memory caching layer.",
        "max_words": 65,
        "required_facts": [
            {"label": "redis_features", "patterns": [r"redis", r"data structure|persist|replicat|pub"]},
            {"label": "memcached_simple", "patterns": [r"memcached", r"simple|key-?value|multi-?thread|volatile"]},
        ],
    },
    {
        "id": "ts_concise_cmp_05",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare monorepos and polyrepos for a fast-growing engineering team.",
        "max_words": 65,
        "required_facts": [
            {"label": "monorepo", "patterns": [r"monorepo", r"atomic|shared|single repo"]},
            {"label": "polyrepo", "patterns": [r"polyrepo", r"isolat|autonom|access control|independent"]},
        ],
    },
    {
        "id": "ts_concise_cmp_06",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare batch processing and stream processing for fraud detection.",
        "max_words": 65,
        "required_facts": [
            {"label": "batch", "patterns": [r"batch", r"periodic|schedul|high.*latency|historical"]},
            {"label": "stream", "patterns": [r"stream", r"real-?time|low.*latency|immediate|event"]},
        ],
    },
    {
        "id": "ts_concise_cmp_07",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare optimistic locking and pessimistic locking in database concurrency control.",
        "max_words": 65,
        "required_facts": [
            {"label": "optimistic", "patterns": [r"optimistic", r"version|conflict.*commit|retry"]},
            {"label": "pessimistic", "patterns": [r"pessimistic", r"lock.*read|block|contention"]},
        ],
    },
    {
        "id": "ts_concise_cmp_08",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare container virtualization and traditional virtual machines for microservice deployment.",
        "max_words": 65,
        "required_facts": [
            {"label": "containers", "patterns": [r"container", r"shared kernel|lightweight|fast.*start"]},
            {"label": "vms", "patterns": [r"virtual machine|\bvm\b", r"hypervisor|guest os|stronger.*isolat"]},
        ],
    },
    {
        "id": "ts_concise_cmp_09",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "structured"],
        "prompt": "Compare offset-based pagination and cursor-based pagination for large social feeds.",
        "max_words": 65,
        "required_facts": [
            {"label": "offset", "patterns": [r"offset", r"skip|slow|drift|duplicate"]},
            {"label": "cursor", "patterns": [r"cursor|keyset", r"stable|index|fast|consistent"]},
        ],
    },
    {
        "id": "ts_concise_cmp_10",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["concise"],
        "user_profile_preferences": ["concise", "expand_acronyms"],
        "prompt": "Compare LoRA fine-tuning and full-parameter fine-tuning for adapting an open-weights LLM.",
        "max_words": 65,
        "required_facts": [
            {"label": "lora", "patterns": [r"lora", r"low-?rank|adapter|frozen|memory|vram"]},
            {"label": "full_ft", "patterns": [r"full", r"all weight|all parameter|compute|capacity"]},
        ],
    },
]
