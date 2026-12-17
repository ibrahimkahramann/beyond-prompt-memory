"""40 single-preference `structured` test items (4 task families x 10 unique questions).

Includes 10 held-out OOD `option_comparison` questions (`is_ood_task_family=True`).
"""

from __future__ import annotations

from typing import Dict, List

TEST_STRUCTURED_ITEMS: List[Dict[str, object]] = [
    # --- technical_qa (10) ---
    {
        "id": "ts_struct_qa_01",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Explain the core phases of a TLS 1.3 handshake between a browser and a server.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "client_hello", "patterns": [r"client.*hello|cipher|key share"]},
            {"label": "cert_auth", "patterns": [r"certif|authenticat|verify"]},
            {"label": "session_keys", "patterns": [r"session key|symmetric|encrypt"]},
        ],
    },
    {
        "id": "ts_struct_qa_02",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "What are the main causes of memory fragmentation and how do allocators mitigate it?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "fragmentation_types", "patterns": [r"internal|external|gap|non-?contiguous"]},
            {"label": "allocation_pattern", "patterns": [r"allocat|free|variable.*size"]},
            {"label": "mitigation", "patterns": [r"slab|pool|compact|buddy|arena"]},
        ],
    },
    {
        "id": "ts_struct_qa_03",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Explain the key design principles behind zero-trust network architecture.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "verify_explicitly", "patterns": [r"verify|never trust|authenticat"]},
            {"label": "least_privilege", "patterns": [r"least privilege|minimal access"]},
            {"label": "microsegmentation", "patterns": [r"segment|lateral|breach"]},
        ],
    },
    {
        "id": "ts_struct_qa_04",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "How does a columnar storage format like Apache Parquet speed up analytical queries?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "column_pruning", "patterns": [r"only.*column|needed column|projection|prun"]},
            {"label": "compression", "patterns": [r"compress|encoding|dictionary|rle"]},
            {"label": "predicate_pushdown", "patterns": [r"row group|min/max|statistic|skip|pushdown"]},
        ],
    },
    {
        "id": "ts_struct_qa_05",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "What factors cause GPU underutilization during transformer model training?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "data_loading", "patterns": [r"data load|i/o|cpu bottleneck|input pipeline"]},
            {"label": "communication", "patterns": [r"all-?reduce|network|communicat|sync"]},
            {"label": "batch_or_kernel", "patterns": [r"batch size|kernel launch|memory bandwidth|bubble"]},
        ],
    },
    {
        "id": "ts_struct_qa_06",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Explain the key differences between unit tests, integration tests, and end-to-end tests.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "unit", "patterns": [r"unit", r"isolated|single function|fast|mock"]},
            {"label": "integration", "patterns": [r"integration", r"component|service|database|interact"]},
            {"label": "e2e", "patterns": [r"end-?to-?end|e2e", r"full.*workflow|user.*flow|slow"]},
        ],
    },
    {
        "id": "ts_struct_qa_07",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Explain how an LSM-tree storage engine handles high write throughput.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "memtable_wal", "patterns": [r"memtable|in-?memory|append|wal|sequential"]},
            {"label": "sstable_flush", "patterns": [r"sstable|flush|immutable|disk"]},
            {"label": "compaction", "patterns": [r"compact|merge|bloom filter"]},
        ],
    },
    {
        "id": "ts_struct_qa_08",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "What are the primary threats mitigated by sandboxing untrusted plugin code?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "filesystem", "patterns": [r"file\s*system|secret|disk"]},
            {"label": "network", "patterns": [r"network|exfiltrat|outbound"]},
            {"label": "resources", "patterns": [r"cpu|memory|dos|resource|privilege"]},
        ],
    },
    {
        "id": "ts_struct_qa_09",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Explain the main ways browser caching uses HTTP headers to avoid redundant downloads.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "cache_control", "patterns": [r"cache-?control|max-?age"]},
            {"label": "validators", "patterns": [r"etag|last-?modified|if-?none-?match"]},
            {"label": "status_304", "patterns": [r"304|not modified|revalidat"]},
        ],
    },
    {
        "id": "ts_struct_qa_10",
        "task_family": "technical_qa",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "What are the core steps required to safely migrate a live database table without downtime?",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "expand_dual_write", "patterns": [r"expand|dual-?writ|new column|backward"]},
            {"label": "backfill", "patterns": [r"backfill|copy|migrate.*existing|batch"]},
            {"label": "switch_contract", "patterns": [r"switch|cutover|contract|drop.*old"]},
        ],
    },
    # --- summarization (10) ---
    {
        "id": "ts_struct_sum_01",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this incident review:\n"
            "During peak checkout hours, an unbounded retry policy in the shipping estimator "
            "amplified a brief carrier slowdown into 12x normal load. Engineers mitigated the "
            "outage by enabling response caching for ZIP-code rates, adding jittered backoff "
            "caps, and isolating shipping calls into a separate thread pool."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "root_cause", "patterns": [r"retry", r"12x|amplif"]},
            {"label": "caching", "patterns": [r"cach", r"zip"]},
            {"label": "isolation_backoff", "patterns": [r"backoff|jitter", r"thread pool|isolat"]},
        ],
    },
    {
        "id": "ts_struct_sum_02",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this Kubernetes hardening plan:\n"
            "All production workloads must run as non-root users with read-only root filesystems. "
            "NetworkPolicies will deny cross-namespace traffic by default, and admission webhooks "
            "will reject container images that lack signed provenance attestations."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "non_root_ro", "patterns": [r"non-?root", r"read-?only"]},
            {"label": "network_policy", "patterns": [r"networkpolic|namespace", r"deny"]},
            {"label": "signed_images", "patterns": [r"sign|attestation|webhook"]},
        ],
    },
    {
        "id": "ts_struct_sum_03",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this feature launch memo:\n"
            "The new collaborative editor introduces CRDT-based state merging for offline edits, "
            "presence cursors updated over WebSockets every 100 ms, and versioned snapshots stored "
            "every 50 operations so users can inspect document history."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "crdt", "patterns": [r"crdt", r"offline|merg"]},
            {"label": "presence", "patterns": [r"cursor|presence", r"websocket|100\s*ms"]},
            {"label": "snapshots", "patterns": [r"snapshot|history", r"50"]},
        ],
    },
    {
        "id": "ts_struct_sum_04",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this FinOps report:\n"
            "Cloud spend dropped 29% in Q3 through three actions: shifting stateless batch jobs "
            "to spot instances with checkpointing, downsizing over-provisioned staging databases, "
            "and deleting 14 TB of orphaned block storage snapshots."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "spot_jobs", "patterns": [r"spot", r"batch|checkpoint"]},
            {"label": "staging_db", "patterns": [r"staging", r"downsiz|over-?provision"]},
            {"label": "orphaned_snapshots", "patterns": [r"14\s*tb|orphan|snapshot"]},
        ],
    },
    {
        "id": "ts_struct_sum_05",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this speech-recognition evaluation:\n"
            "Fine-tuning Whisper-medium on domain-specific medical dictation lowered word error "
            "rate from 11.8% to 4.9%. Adding a custom pronunciation lexicon fixed drug-name "
            "misspellings, while voice activity detection trimmed silent segments to cut decode cost."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "wer_drop", "patterns": [r"4\.9%", r"11\.8%|wer|word error"]},
            {"label": "lexicon", "patterns": [r"lexicon", r"drug"]},
            {"label": "vad", "patterns": [r"voice activity|silen", r"cost|trim"]},
        ],
    },
    {
        "id": "ts_struct_sum_06",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this GraphQL gateway proposal:\n"
            "To prevent abusive nested queries, the gateway will enforce a maximum query depth "
            "of 6, compute static complexity scores before execution, and require persisted query "
            "hashes for all public mobile clients."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "depth_limit", "patterns": [r"depth", r"\b6\b"]},
            {"label": "complexity", "patterns": [r"complexity", r"static|score"]},
            {"label": "persisted_queries", "patterns": [r"persisted", r"hash|mobile"]},
        ],
    },
    {
        "id": "ts_struct_sum_07",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this supply-chain security memo:\n"
            "Engineering adopted pinned SHA-256 hashes for all Python wheels, enabled automated "
            "Dependabot vulnerability pull requests, and mirrored approved packages into an "
            "internal artifact registry so builds remain isolated from public registry outages."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "pinned_hashes", "patterns": [r"sha-?256|pin|hash"]},
            {"label": "dependabot", "patterns": [r"dependabot|vulnerabilit"]},
            {"label": "internal_mirror", "patterns": [r"mirror|internal.*registry|outage"]},
        ],
    },
    {
        "id": "ts_struct_sum_08",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this edge compute pilot:\n"
            "Running A/B experiment assignment at CDN edge workers eliminated origin round-trips, "
            "improved Core Web Vitals by removing client-side flicker, and logged exposure events "
            "asynchronously to BigQuery via batched beacons."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "edge_assignment", "patterns": [r"edge|worker", r"origin|round-?trip"]},
            {"label": "no_flicker", "patterns": [r"flicker|web vitals"]},
            {"label": "async_bigquery", "patterns": [r"bigquery|beacon|asynchron"]},
        ],
    },
    {
        "id": "ts_struct_sum_09",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Summarize this developer productivity survey:\n"
            "Engineers cited three top bottlenecks: slow local Docker builds on ARM laptops, "
            "unclear ownership of flaky staging environments, and fragmented API documentation "
            "split across wikis and Swagger files."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "docker_arm", "patterns": [r"docker", r"arm"]},
            {"label": "staging_ownership", "patterns": [r"staging", r"ownership|flaky"]},
            {"label": "fragmented_docs", "patterns": [r"doc", r"wiki|swagger|fragment"]},
        ],
    },
    {
        "id": "ts_struct_sum_10",
        "task_family": "summarization",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Summarize this database disaster-recovery test:\n"
            "Simulating a full us-east-1 outage confirmed that automated failover promoted the "
            "us-west-2 replica in 48 seconds with zero committed data loss. Read traffic shifted "
            "smoothly via weighted DNS, though background cron workers needed manual restart."
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "failover_time", "patterns": [r"48\s*sec", r"us-west-2|replica|zero.*loss"]},
            {"label": "dns_shift", "patterns": [r"dns", r"read"]},
            {"label": "cron_gap", "patterns": [r"cron", r"manual"]},
        ],
    },
    # --- code_explanation (10) ---
    {
        "id": "ts_struct_code_01",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python LRU cache wrapper works:\n"
            "```python\n"
            "from collections import OrderedDict\n"
            "class LRUCache:\n"
            "    def __init__(self, cap):\n"
            "        self.cap = cap\n"
            "        self.data = OrderedDict()\n"
            "    def get(self, k):\n"
            "        if k not in self.data:\n"
            "            return None\n"
            "        self.data.move_to_end(k)\n"
            "        return self.data[k]\n"
            "    def put(self, k, v):\n"
            "        self.data[k] = v\n"
            "        self.data.move_to_end(k)\n"
            "        if len(self.data) > self.cap:\n"
            "            self.data.popitem(last=False)\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "ordered_dict", "patterns": [r"ordereddict", r"order|recency"]},
            {"label": "move_to_end", "patterns": [r"move_to_end|most recent"]},
            {"label": "evict_oldest", "patterns": [r"popitem|evict|oldest|least recently"]},
        ],
    },
    {
        "id": "ts_struct_code_02",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python rate-limited worker pool processes jobs:\n"
            "```python\n"
            "from concurrent.futures import ThreadPoolExecutor\n"
            "def process_batch(items, fn, max_workers=4):\n"
            "    results = []\n"
            "    with ThreadPoolExecutor(max_workers=max_workers) as ex:\n"
            "        for out in ex.map(fn, items):\n"
            "            if out is not None:\n"
            "                results.append(out)\n"
            "    return results\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "thread_pool", "patterns": [r"threadpoolexecutor|thread", r"4|max_workers"]},
            {"label": "ordered_map", "patterns": [r"map", r"parallel|concurrent|order"]},
            {"label": "filters_none", "patterns": [r"none", r"filter|skip|discard"]},
        ],
    },
    {
        "id": "ts_struct_code_03",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python union-find structure works:\n"
            "```python\n"
            "class DSU:\n"
            "    def __init__(self, n):\n"
            "        self.p = list(range(n))\n"
            "    def find(self, x):\n"
            "        if self.p[x] != x:\n"
            "            self.p[x] = self.find(self.p[x])\n"
            "        return self.p[x]\n"
            "    def union(self, a, b):\n"
            "        self.p[self.find(a)] = self.find(b)\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "parent_array", "patterns": [r"parent|root|disjoint"]},
            {"label": "path_compression", "patterns": [r"path compression|flatten|recurs"]},
            {"label": "union_merge", "patterns": [r"union|merge|connect"]},
        ],
    },
    {
        "id": "ts_struct_code_04",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python file-hashing helper computes a SHA-256 digest:\n"
            "```python\n"
            "import hashlib\n"
            "def sha256_file(path, chunk_size=65536):\n"
            "    h = hashlib.sha256()\n"
            "    with open(path, 'rb') as f:\n"
            "        while chunk := f.read(chunk_size):\n"
            "            h.update(chunk)\n"
            "    return h.hexdigest()\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "binary_chunks", "patterns": [r"chunk|65536|64\s*kb", r"binary|memory"]},
            {"label": "incremental_hash", "patterns": [r"update", r"sha-?256"]},
            {"label": "hex_output", "patterns": [r"hex|hexdigest"]},
        ],
    },
    {
        "id": "ts_struct_code_05",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this SQL upsert statement works:\n"
            "```sql\n"
            "INSERT INTO user_stats (user_id, visits, last_seen)\n"
            "VALUES ($1, 1, NOW())\n"
            "ON CONFLICT (user_id) DO UPDATE\n"
            "SET visits = user_stats.visits + 1,\n"
            "    last_seen = EXCLUDED.last_seen;\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "insert_new", "patterns": [r"insert", r"new|visits.*1"]},
            {"label": "conflict_update", "patterns": [r"conflict|exist", r"increment|visits \+ 1"]},
            {"label": "excluded_ts", "patterns": [r"last_seen|excluded|timestamp"]},
        ],
    },
    {
        "id": "ts_struct_code_06",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python exponential moving average class works:\n"
            "```python\n"
            "class EMA:\n"
            "    def __init__(self, alpha=0.2):\n"
            "        self.alpha = alpha\n"
            "        self.value = None\n"
            "    def update(self, x):\n"
            "        if self.value is None:\n"
            "            self.value = x\n"
            "        else:\n"
            "            self.value = self.alpha * x + (1 - self.alpha) * self.value\n"
            "        return self.value\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "init_first", "patterns": [r"first|initial", r"none|x"]},
            {"label": "weighted_blend", "patterns": [r"alpha|weight", r"previous|1 - alpha"]},
            {"label": "smoothing", "patterns": [r"smooth|recent|moving average"]},
        ],
    },
    {
        "id": "ts_struct_code_07",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python breadth-first search finds shortest unweighted path lengths:\n"
            "```python\n"
            "from collections import deque\n"
            "def bfs_dist(graph, start):\n"
            "    dist = {start: 0}\n"
            "    q = deque([start])\n"
            "    while q:\n"
            "        u = q.popleft()\n"
            "        for v in graph[u]:\n"
            "            if v not in dist:\n"
            "                dist[v] = dist[u] + 1\n"
            "                q.append(v)\n"
            "    return dist\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "fifo_queue", "patterns": [r"queue|deque|fifo|level"]},
            {"label": "visited_dist", "patterns": [r"dist", r"visited|not in dist"]},
            {"label": "shortest_hops", "patterns": [r"shortest|dist\[u\] \+ 1|hop|unweighted"]},
        ],
    },
    {
        "id": "ts_struct_code_08",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python memoized property descriptor works:\n"
            "```python\n"
            "class cached_prop:\n"
            "    def __init__(self, fn):\n"
            "        self.fn = fn\n"
            "        self.name = fn.__name__\n"
            "    def __get__(self, inst, owner=None):\n"
            "        if inst is None:\n"
            "            return self\n"
            "        val = self.fn(inst)\n"
            "        inst.__dict__[self.name] = val\n"
            "        return val\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "descriptor_get", "patterns": [r"descriptor|__get__", r"class|inst is none"]},
            {"label": "lazy_eval", "patterns": [r"lazy|first access|comput"]},
            {"label": "instance_cache", "patterns": [r"__dict__|cach|subsequent"]},
        ],
    },
    {
        "id": "ts_struct_code_09",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": (
            "Explain how this Python reservoir sampling function works:\n"
            "```python\n"
            "import random\n"
            "def sample_k(stream, k):\n"
            "    res = []\n"
            "    for i, item in enumerate(stream):\n"
            "        if i < k:\n"
            "            res.append(item)\n"
            "        else:\n"
            "            j = random.randint(0, i)\n"
            "            if j < k:\n"
            "                res[j] = item\n"
            "    return res\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "initial_fill", "patterns": [r"first\s*k|i < k", r"fill|initial"]},
            {"label": "prob_replace", "patterns": [r"replac", r"randint|probabilit|k\s*/"]},
            {"label": "uniform_stream", "patterns": [r"uniform|equal|unknown length|stream"]},
        ],
    },
    {
        "id": "ts_struct_code_10",
        "task_family": "code_explanation",
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": (
            "Explain how this Python bounded priority queue keeps the top-k largest items:\n"
            "```python\n"
            "import heapq\n"
            "def top_k(stream, k):\n"
            "    heap = []\n"
            "    for x in stream:\n"
            "        if len(heap) < k:\n"
            "            heapq.heappush(heap, x)\n"
            "        elif x > heap[0]:\n"
            "            heapq.heapreplace(heap, x)\n"
            "    return sorted(heap, reverse=True)\n"
            "```"
        ),
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "min_heap", "patterns": [r"min-?heap|heapq", r"heap\[0\]|smallest"]},
            {"label": "replace_larger", "patterns": [r"heapreplace|replac", r"larger|greater"]},
            {"label": "sorted_desc", "patterns": [r"sort|descending|reverse", r"o\(.*log\s*k\)|memory|k"]},
        ],
    },
    # --- option_comparison (10 — HELD-OUT OOD TASK FAMILY) ---
    {
        "id": "ts_struct_cmp_01",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Compare Apache Kafka and RabbitMQ for event-driven microservice messaging.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "kafka_log", "patterns": [r"kafka", r"log|replay|partition|throughput"]},
            {"label": "rabbit_routing", "patterns": [r"rabbitmq", r"broker|exchange|routing|queue"]},
            {"label": "use_case", "patterns": [r"stream|analytics|task|complex routing"]},
        ],
    },
    {
        "id": "ts_struct_cmp_02",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare blue-green deployments and canary releases for rolling out backend services.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "blue_green", "patterns": [r"blue-?green", r"two.*environment|instant|switch|rollback"]},
            {"label": "canary", "patterns": [r"canary", r"gradual|small.*percent|subset"]},
            {"label": "tradeoff", "patterns": [r"cost|blast radius|infra|risk"]},
        ],
    },
    {
        "id": "ts_struct_cmp_03",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Compare GraphQL and REST for building a multi-client mobile and web backend.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "graphql_flex", "patterns": [r"graphql", r"over-?fetching|under-?fetching|single endpoint|exact"]},
            {"label": "rest_caching", "patterns": [r"rest", r"http cach|resource|stateless|endpoint"]},
            {"label": "complexity", "patterns": [r"complex|schema|tooling|learning"]},
        ],
    },
    {
        "id": "ts_struct_cmp_04",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare SQLite and PostgreSQL for an embedded desktop tool versus a multi-user web app.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "sqlite_embedded", "patterns": [r"sqlite", r"file|serverless|embedded|zero.*config"]},
            {"label": "postgres_concurrency", "patterns": [r"postgres", r"concurrent|client-?server|multi-?user"]},
            {"label": "write_tradeoff", "patterns": [r"write|lock|scale|network"]},
        ],
    },
    {
        "id": "ts_struct_cmp_05",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Compare dense vector search and lexical BM25 search for technical documentation retrieval.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "dense_semantic", "patterns": [r"dense|vector|embedding", r"semantic|synonym|meaning"]},
            {"label": "bm25_exact", "patterns": [r"bm25|lexical", r"exact|keyword|identifier|rare"]},
            {"label": "hybrid_tradeoff", "patterns": [r"hybrid|compute|latency|combin"]},
        ],
    },
    {
        "id": "ts_struct_cmp_06",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare Terraform and Ansible for managing cloud infrastructure and server configuration.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "terraform_prov", "patterns": [r"terraform", r"declarative|state|provision"]},
            {"label": "ansible_cfg", "patterns": [r"ansible", r"configur|agentless|ssh|procedural|playbook"]},
            {"label": "complementary", "patterns": [r"together|combin|lifecycle|immutab"]},
        ],
    },
    {
        "id": "ts_struct_cmp_07",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Compare static typing and dynamic typing for maintaining a large backend codebase.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "static_safety", "patterns": [r"static", r"compile|early|refactor|ide|bug"]},
            {"label": "dynamic_speed", "patterns": [r"dynamic", r"runtime|prototyp|flexib|concise"]},
            {"label": "tradeoff", "patterns": [r"boilerplate|test|team|maintenance"]},
        ],
    },
    {
        "id": "ts_struct_cmp_08",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare stateful session cookies and stateless JWTs for web authentication.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "session_revoke", "patterns": [r"session|cookie", r"server.*store|revok"]},
            {"label": "jwt_stateless", "patterns": [r"jwt", r"stateless|self-?contained|signature|scale"]},
            {"label": "security_tradeoff", "patterns": [r"revocation|expir|size|lookup"]},
        ],
    },
    {
        "id": "ts_struct_cmp_09",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "concise"],
        "prompt": "Compare synchronous REST calls and asynchronous event queues between microservices.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "sync_coupling", "patterns": [r"synchronous|rest", r"immediate|tight.*coupl|wait"]},
            {"label": "async_resilience", "patterns": [r"asynchronous|queue", r"decoupl|buffer|retry|resilien"]},
            {"label": "observability", "patterns": [r"debug|eventual|order|trace|complex"]},
        ],
    },
    {
        "id": "ts_struct_cmp_10",
        "task_family": "option_comparison",
        "is_ood_task_family": True,
        "active_preferences": ["structured"],
        "user_profile_preferences": ["structured", "expand_acronyms"],
        "prompt": "Compare prompt-based personalization and activation steering for adapting LLM behavior.",
        "required_min_bullets": 3,
        "required_facts": [
            {"label": "prompt_based", "patterns": [r"prompt", r"token|context|text|black-?box|easy"]},
            {"label": "steering", "patterns": [r"steering|activation", r"hidden|layer|vector|open-?weight"]},
            {"label": "tradeoff", "patterns": [r"cost|accuracy|control|tuning|latency"]},
        ],
    },
]
