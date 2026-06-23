<!-- Context: standards/performance-patterns | Priority: high | Version: 1.0 | Updated: 2026-06-23 -->

# Performance Patterns

**Purpose**: Universal patterns for preventing, detecting, and fixing performance issues.

---

## Performance Philosophy

**Performance is not optimization — it's architecture.** 
The best performance fix is to not need one. Design for performance from the start, but don't optimize prematurely.

### Key Principles
1. **Measure first** — without data, every "optimization" is a guess
2. **Profile, don't assume** — developer intuition about bottlenecks is wrong >80% of the time
3. **Target the bottleneck** — fixing the wrong thing makes things worse
4. **Acceptable is fast enough** — don't optimize beyond requirements
5. **N+1 is the most common killer** — especially in ORMs and API calls

---

## Performance Analysis Workflow

### Step 1: Define Performance Requirements
```
Critical: User-facing latency < 200ms p95
High: API responses < 500ms p99
Medium: Batch jobs < 5 minutes
Low: Background tasks < 1 hour
```

### Step 2: Establish Baselines
Before ANY optimization:
- Instrument the system (metrics, traces, logs)
- Run load tests to establish baseline
- Identify and document the bottleneck

### Step 3: Profile the System
Use the **90/10 rule**: 90% of execution time is in 10% of the code.

| Tool | For | Example |
|------|-----|---------|
| CPU Profiler | Hot functions | `perf`, `py-spy`, `clinic` |
| Memory Profiler | Allocations/leaks | `heapprof`, `malloc-trace` |
| I/O Profiler | Disk/network | `iotop`, `tcpdump`, `wireshark` |
| APM | Production traces | OpenTelemetry, Datadog, Grafana |
| Load Testing | Throughput/latency | `k6`, `wrk2`, `locust`, `artillery` |

### Step 4: Isolate & Fix
Fix ONE bottleneck at a time. Re-measure after each change.

---

## Common Bottlenecks & Solutions

### CPU-Bound
| Pattern | Symptom | Solution |
|---------|---------|----------|
| Hot loops | High CPU in tight loop | Vectorization, early exit, caching |
| Inefficient algorithms | O(n²) or worse on large data | Better algorithm/ data structure |
| String manipulation | Lots of concat/parse | StringBuilder, streaming |
| Serialization/deserialization | JSON parse in hot path | Binary format, schema-aware parsing |
| Regex in hot path | High CPU in regex | Pre-compile, simpler string ops |

### Memory-Bound
| Pattern | Symptom | Solution |
|---------|---------|----------|
| Object churn | High GC/alloc rate | Object pooling, reuse buffers |
| Large object graphs | High heap usage | Lazy loading, pagination |
| Memory leaks | Growing RSS over time | Weak references, better lifecycle |
| Cache bloat | Too much cached data | Eviction policy, smaller keys |

### I/O-Bound
| Pattern | Symptom | Solution |
|---------|---------|----------|
| N+1 queries | Many small DB round-trips | Batch queries, eager loading, dataloader |
| Synchronous I/O | Threads blocked waiting | Async/await, non-blocking I/O |
| Chatty APIs | Many small network calls | Batch endpoints, GraphQL, bulk API |
| No connection pooling | Connection setup per request | Pool connections, reuse |
| Blocking on same resource | Contention | Queue writes, shard reads |

### Database-Bound
| Pattern | Symptom | Solution |
|---------|---------|----------|
| Missing index | Full table scans | Add index (measure first!) |
| Wrong index | Index not used | Analyze query plans |
| SELECT * | Unnecessary column transfer | Select only needed columns |
| ORM overhead | N+1 from lazy loading | Eager load, batching, raw query |
| Lock contention | Deadlocks, lock waits | Shorter transactions, optimistic locking |

---

## Caching Strategy

### Cache Levels (from fastest to slowest)
1. **L1: In-process memory** — fastest, limited size (LRU, TTL)
2. **L2: Distributed cache** — Redis/Memcached, shared across instances
3. **L3: CDN/Edge** — Static assets, API responses at edge
4. **L4: Database query cache** — Repeated query results

### Cache Patterns
| Pattern | Description | When |
|---------|-------------|------|
| **Cache-Aside** | App checks cache first, falls back to DB | General purpose |
| **Read-Through** | Cache auto-fills on miss | Read-heavy workloads |
| **Write-Through** | Write to cache and DB simultaneously | Write-heavy, consistency critical |
| **Write-Behind** | Write to cache, async write to DB | High write throughput |
| **Refresh-Ahead** | Proactively refresh before expiry | Predictable access patterns |
| **Stale-While-Revalidate** | Serve stale, refresh in background | Latency-sensitive, staleness acceptable |

### Caching Rules
- **Cache invalidation is hard** — prefer TTL-based expiration
- **Never cache auth/session data in shared cache** — security risk
- **Cache at the right level** — cache computed results, not raw data
- **Monitor cache hit rate** — <80% hit rate means wrong cache strategy

---

## Async & Concurrency Patterns

| Pattern | Description | Best For |
|---------|-------------|----------|
| **Async/Await** | Non-blocking I/O | I/O-bound operations |
| **Worker Pool** | Fixed number of workers processing queue | CPU-bound, rate-limited tasks |
| **Event Loop** | Single thread, async callbacks | High-concurrency I/O (Node.js, Python asyncio) |
| **Actor Model** | Isolated state, message passing | Distributed state management |
| **Reactor** | Event demultiplexing | Network servers |
| **Pipeline** | Stages connected by channels | Data processing chains |
| **Fan-Out/Fan-In** | Parallelize work, collect results | Embarrassingly parallel tasks |

### Concurrency Pitfalls
- **Race conditions** — use locks/atomic ops but minimize scope
- **Deadlock** — acquire locks in consistent order
- **Starvation** — ensure fair scheduling (fair queues, work-stealing)
- **Priority inversion** — beware low-priority task blocking high-priority
- **Thread explosion** — thread-per-request doesn't scale; use async/evented

---

## HTTP/REST Performance

| Optimization | Impact | Effort |
|-------------|--------|--------|
| Compression (gzip, brotli) | 50-80% smaller payloads | Low |
| HTTP/2 multiplexing | Eliminate head-of-line blocking | Medium |
| Keep-Alive connections | Reuse TCP connections | Low |
| Response pagination | Limit payload size | Medium |
| ETag/If-None-Match | Conditional requests | Low |
| Preload/prefetch hints | Speculative loading | Medium |
| GraphQL | Selective field queries | High |
| Streaming | Chunked responses for large data | Medium |
| CDN caching | Edge-serving of content | Medium |

---

## Observability for Performance

### MUST track in every system:
- **p50, p95, p99 latency** — don't just track average
- **Error rate** — 4xx vs 5xx separate
- **Throughput** — requests/second
- **Resource utilization** — CPU, memory, I/O, network
- **GC metrics** — frequency, pause time
- **Connection pool status** — active, idle, waiting
- **Queue depth** — for async workers

### Alert Thresholds
| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| Latency p95 | > 200ms | > 500ms | Investigate recent changes |
| Error rate | > 1% | > 5% | Rollback or fix |
| CPU | > 70% avg | > 90% avg | Scale up/out |
| Memory | > 80% | > 95% | Add resources |
| Queue depth | > 1000 | > 5000 | Scale workers |

---

## Optimization Checklist

- [ ] Performance requirements defined BEFORE implementation
- [ ] Baseline measurements taken before any optimization
- [ ] Single bottleneck identified and targeted per iteration
- [ ] Each optimization is A/B testable or quantitatively verified
- [ ] Caching strategy documented (what, where, TTL, invalidation)
- [ ] N+1 queries eliminated in all critical paths
- [ ] Async patterns used for I/O-bound operations
- [ ] Connection pooling configured properly
- [ ] Database queries have appropriate indexes
- [ ] Response compression enabled
- [ ] CDN configured for static assets
- [ ] Observability instrumentation in place (p50/p95/p99, error rate, throughput)
- [ ] Load testing validates performance requirements
- [ ] Performance regression tests automated
