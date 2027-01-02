# Developer Mastery Progress Tracker

> **📖 Live Reader App:** [https://shreyam14.github.io/dev-mastery-hub/](https://shreyam14.github.io/dev-mastery-hub/)  
> *(Tip: Open on your phone and tap **Add to Home Screen** for 1-tap daily reading — no chat scrolling required!)*

> [!TIP]
> This README is your living daily log across all 4 automated 5-minute tracks. Every scheduled run automatically updates the **Dashboard**, **Phase Checklists**, **Daily Log**, **AWS \$0 Cleanup Audit**, and **LeetCode Pattern Tracker**, then pushes straight to GitHub and GitHub Pages.

**Started:** December 26, 2026 · **Time Zone:** `Asia/Kolkata` (IST) · **Primary Languages:** TypeScript, SQL/JSON, AWS CLI

---

## Track Dashboard

| Track | Tag | Schedule (IST) | Current Day | Current Phase | Completed | Quick Checks | Last Updated | Next Run |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| AWS Master Engineer | `☁️ [AWS]` | 8:00 AM daily | Day 7 | Phase 1: Foundations | 0 | 0 | 2027-01-02 | Jan 3, 8:00 AM |
| React + Next.js | `⚛️ [REACT-NEXT]` | 9:00 AM daily | Day 7 | Phase 1: Modern React & TS | 0 | 0 | 2027-01-02 | Jan 3, 9:00 AM |
| Coveo | `🔎 [COVEO]` | 1:00 PM daily | Day 7 | Phase 1: Platform Foundations | 0 | 0 | 2027-01-02 | Jan 3, 1:00 PM |
| LeetCode (TypeScript) | `🧠 [LEETCODE]` | 7:00 PM daily | Day 8 | Phase 1: Two Pointers | 0 | 0 | 2027-01-02 | Jan 3, 7:00 PM |

---

## Learning Architecture

```mermaid
flowchart LR
  subgraph Daily["Daily 5-Min Tracks (IST)"]
    A["8:00 AM - AWS"] --> D["Daily Log & Dashboard"]
    R["9:00 AM - React + Next.js"] --> D
    C["1:00 PM - Coveo"] --> D
    L["7:00 PM - LeetCode TS"] --> D
  end
  D --> P["GitHub Pages Reader"]
  D --> W["Weekly Review & Drills"]
```

---

## Phase Milestone Checklists

### ☁️ AWS Master Engineer
- [ ] **Phase 1 (Days 1–12):** Foundations, Billing Safety & IAM
- [ ] **Phase 2 (Days 13–28):** Compute & Storage (EC2, EBS, S3, EFS, ASG, ALB)
- [ ] **Phase 3 (Days 29–42):** Networking (VPC, Subnets, Routes, Route 53, CloudFront, WAF)
- [ ] **Phase 4 (Days 43–54):** Databases & Caching (RDS, Aurora, DynamoDB, ElastiCache)
- [ ] **Phase 5 (Days 55–70):** Serverless & Event-Driven (Lambda, API GW, SQS, SNS, EventBridge, Step Functions)
- [ ] **Phase 6 (Days 71–88):** Containers, IaC & DevOps (Docker, ECR, ECS, EKS, CloudFormation, CI/CD)
- [ ] **Phase 7 (Days 89–100):** Observability, Governance & FinOps (CloudWatch, CloudTrail, KMS, SCPs)
- [ ] **Phase 8 (Days 101+):** Production Capstones & Incident Drills

### ⚛️ React + Next.js (TypeScript)
- [ ] **Phase 1 (Days 1–12):** Modern React & TypeScript Foundations
- [ ] **Phase 2 (Days 13–24):** Performance, Suspense & React 19 Patterns
- [ ] **Phase 3 (Days 25–42):** Next.js App Router Core (RSC, Caching, Server Actions, Streaming)
- [ ] **Phase 4 (Days 43–60):** Production Next.js (Auth, Zod, Testing, Vitals, Security, Deploy)
- [ ] **Phase 5 (Days 61+):** End-to-End Capstones & Frontend System Design

### 🔎 Coveo
- [ ] **Phase 1 (Days 1–10):** Platform Mental Model, Fields, Search API & Late Binding
- [ ] **Phase 2 (Days 11–20):** Indexing, Connectors, Push/Stream API & Python IPEs
- [ ] **Phase 3 (Days 21–38):** Coveo Headless + React/Next.js, Token Minting & Analytics
- [ ] **Phase 4 (Days 39–52):** Query Pipelines, ML (ART/QS/DNE), A/B Tests & RGA/RAG
- [ ] **Phase 5 (Days 53+):** Debugging Playbooks, Multi-Tenant Architecture & Capstones

### 🧠 LeetCode (TypeScript)
- [ ] **Phase 1 (Days 1–12):** Arrays, Hashing & Two Pointers
- [ ] **Phase 2 (Days 13–22):** Sliding Window, Stack & Monotonic Stack
- [ ] **Phase 3 (Days 23–34):** Binary Search & Linked Lists
- [ ] **Phase 4 (Days 35–48):** Trees, Tries & BFS/DFS
- [ ] **Phase 5 (Days 49–62):** Heaps, Backtracking & Intervals
- [ ] **Phase 6 (Days 63–76):** Graphs, Union-Find & Topological Sort
- [ ] **Phase 7 (Days 77–96):** Greedy & Dynamic Programming (1D/2D)
- [ ] **Phase 8 (Days 97+):** Hard Mastery, Bit Manipulation & Timed Mock Sets

---

## Daily Progress Log

*Newest entries are added at the top.*

**Status Legend:** `🆕 Delivered` · `✅ Done` · `🔁 Review` · `⏭️ Skipped` · `🚧 Stuck`

| Date (IST) | Track | Day | Topic / Problem | Status | Micro-Project | Quick Check | Key Takeaway / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2027-01-02 | `🧠 [LEETCODE]` | Day 8 | Valid Palindrome (LC #125) — Two Pointers (Easy) | 🆕 Delivered | 1-deletion twist (LC #680) | Pending | Opposite-ends `charCodeAt` two pointers in O(n) / O(1) |
| 2027-01-02 | `🔎 [COVEO]` | Day 7 | Week 1 Combo Drill: Debug the 4-Bug Docs Portal | 🆕 Delivered | TS `auditCoveoRequest` preflight validator | Pending | Schema, pipeline order, `freezeCurrentValues` & early binding |
| 2027-01-02 | `⚛️ [REACT-NEXT]` | Day 7 | Week 1 Combo Lab: Fix the 4-Bug `TaskBoard` | 🆕 Delivered | Generic `TaskBoard<T>` zero-effect refactor | Pending | Spot uncontrolled init, mutation, redundant effect & missing `key` |
| 2027-01-02 | `☁️ [AWS]` | Day 7 | Week 1 Combo Lab: `$0` Account Hardening Audit | 🆕 Delivered | Read-only `week1-audit.sh` script | Pending | Chain STS, IAM summary, Access Analyzer & Budgets at `$0` |
| 2027-01-01 | `🧠 [LEETCODE]` | Day 7 | Week 1 Pattern Drill + Subarray Sum Equals K (LC #560) — Medium | 🆕 Delivered | 3-drill recall + `[0, 0, 0], k=0` trace | Pending | Fuse Prefix Sum + `Map([[0, 1]])`; check before update |
| 2027-01-01 | `🔎 [COVEO]` | Day 6 | Log Browser, `debug=true` & Relevance Debugging | 🆕 Delivered | TS `diagnoseSearchResponse` + QRE debug Q&A | Pending | Log Browser (index) vs `executionReport` / `rankingInfo` (query) |
| 2027-01-01 | `⚛️ [REACT-NEXT]` | Day 6 | Lifting State, Controlled Inputs & Refs | 🆕 Delivered | `SyncedToolbar` + `QuickSubscribe` (`FormData`) | Pending | React 19 `ref` prop, init `""`, & `useRef` != re-render |
| 2027-01-01 | `☁️ [AWS]` | Day 6 | AWS CLI v2 Mastery: `aws login`, Profiles & Safe Querying | 🆕 Delivered | Read-only `lab` profile + JMESPath query | Pending | `aws login` temp creds (no static keys); env vars > `--profile` |
| 2026-12-31 | `🧠 [LEETCODE]` | Day 6 | Longest Consecutive Sequence (LC #128) — Arrays & Hashing (Medium) | 🆕 Delivered | Return actual sequence (`bestStart`) twist | Pending | Iterate `numSet` + `!has(n - 1)` start filter in O(n) |
| 2026-12-31 | `🔎 [COVEO]` | Day 5 | Document-Level Security: Early vs Late Binding | 🆕 Delivered | TS ACL identity cache simulator + token Q&A | Pending | Early binding + Search Token `userIds`; filters != security |
| 2026-12-31 | `⚛️ [REACT-NEXT]` | Day 5 | Derived State & Avoiding Redundant `useEffect` | 🆕 Delivered | `ProductCatalog` refactor + `key` reset | Pending | Compute during render; `key` resets state; `AbortController` |
| 2026-12-31 | `☁️ [AWS]` | Day 5 | Shared Responsibility & Least-Privilege IAM | 🆕 Delivered | `lab-external-audit` + Access Advisor CLI | Pending | External Analyzer = `$0`; Unused/Internal are paid |
| 2026-12-30 | `🧠 [LEETCODE]` | Day 5 | Product of Array Except Self (LC #238) — Arrays & Hashing (Medium) | 🆕 Delivered | Division-allowed zero-count twist | Pending | Prefix + suffix in O(n)/O(1); normalize JS `-0` |
| 2026-12-30 | `🔎 [COVEO]` | Day 4 | Facets, Tabs & Sorting Mechanics | 🆕 Delivered | TS `buildSearchPayload` + token Q&A | Pending | Tabs in `cq`, `freezeCurrentValues` count match & numeric sort |
| 2026-12-30 | `⚛️ [REACT-NEXT]` | Day 4 | `useState` vs `useReducer` & Immutability | 🆕 Delivered | Typed `todoReducer` + mutation test | Pending | `Object.is` reference equality; ES2023 `.toSorted()` |
| 2026-12-30 | `☁️ [AWS]` | Day 4 | IAM Roles, STS AssumeRole & Temp Credentials | 🆕 Delivered | `lab-readonly-role` + `sts assume-role` CLI | Pending | Trust vs Permissions policy; `ASIA...` temp vs `AKIA...` |
| 2026-12-29 | `🧠 [LEETCODE]` | Day 4 | Top K Frequent Elements (LC #347) — Arrays & Hashing (Medium) | 🆕 Delivered | Bucket-index boundary twist | Pending | Bounded frequency Bucket Sort in O(n); avoid `fill([])` |
| 2026-12-29 | `🔎 [COVEO]` | Day 3 | Search Hubs & Query Pipelines | 🆕 Delivered | TS pipeline router + token Q&A | Pending | Enforce `searchHub` in token; evaluated oldest-to-newest |
| 2026-12-29 | `⚛️ [REACT-NEXT]` | Day 3 | TypeScript Generics in React Components | 🆕 Delivered | Type-safe `Select` + `DataTable` Q&A | Pending | `<T extends { id }>`, `keyof T`, & `.tsx` `<T,>` gotcha |
| 2026-12-29 | `☁️ [AWS]` | Day 3 | Reading & Writing IAM JSON Policies | 🆕 Delivered | `lab-s3-docs-readonly` + CLI simulate Q&A | Pending | Explicit Deny > Allow > Implicit Deny; bucket vs `/*` ARN |
| 2026-12-28 | `🧠 [LEETCODE]` | Day 3 | Group Anagrams (LC #49) — Arrays & Hashing (Medium) | 🆕 Delivered | Sort-by-size & alpha twist | Pending | Delimiter-safe 26-count signature in O(n · k) |
| 2026-12-28 | `🔎 [COVEO]` | Day 2 | Organizations, Sources, Fields & Mappings | 🆕 Delivered | Source schema + Field API Q&A | Pending | Lowercase field rules, immutable types & multi-value facets |
| 2026-12-28 | `⚛️ [REACT-NEXT]` | Day 2 | Component Composition & Typed Props | 🆕 Delivered | `AsyncBanner` + `Card` refactor | Pending | `children` slots, discriminated unions & `ComponentProps` |
| 2026-12-28 | `☁️ [AWS]` | Day 2 | Root Account Lockdown & IAM Fundamentals | 🆕 Delivered | Root MFA + `daily-admin` + CLI Q&A | Pending | IAM is global & Always Free; Users vs Groups vs Roles |
| 2026-12-27 | `🧠 [LEETCODE]` | Day 2 | Valid Anagram (LC #242) — Arrays & Hashing (Easy) | 🆕 Delivered | Unicode `Map` early-exit rewrite | Pending | Single `Int32Array(26)` balance counter in O(n)/O(1) |
| 2026-12-27 | `🔎 [COVEO]` | Day 1 | Why Coveo Exists & Search API Lifecycle | 🆕 Delivered | Typed `buildSearchPayload` TS lab | Pending | `q` vs `aq` vs `cq` + Search Token vs API key |
| 2026-12-27 | `⚛️ [REACT-NEXT]` | Day 1 | The React Rendering Mental Model (`UI = f(state)`) | 🆕 Delivered | SnapshotCounter batching lab | Pending | Render vs Commit; state snapshots & functional updaters |
| 2026-12-27 | `☁️ [AWS]` | Day 1 | Global Infrastructure & \$0 Safety Net | 🆕 Delivered | Zero-Spend Budget & 85% alert | Pending | Regions vs AZs vs Edge; Free vs Paid plan guardrails |
| 2026-12-26 | `🧠 [LEETCODE]` | Day 1 | Two Sum (LC #1) — Arrays & Hashing (Easy) | 🆕 Delivered | — | Pending | Complement lookup via `Map` in O(n) |
| 2026-12-26 | ALL | Setup | Automated 4-track dev curriculum + progress tracker + GitHub Pages reader initialized | ✅ Done | — | — | Staggered at 8 AM, 9 AM, 1 PM, 7 PM IST |

---

## AWS \$0 Cleanup Audit Log

> [!IMPORTANT]
> Any AWS lesson that creates real resources must be recorded here until verified deleted (`✅ Cleaned`). Read-only or simulated labs don't need an entry.

| Date (IST) | Day | Resource(s) Created | Region | Cleanup Status | Verified By |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-31 | Day 5 | `lab-external-audit` IAM Access Analyzer (`ACCOUNT` / External, optional lab) | Current region | ⏳ Keep or delete (`$0` Always Free) | Pending user check |
| 2026-12-30 | Day 4 | `lab-readonly-role` IAM Role (optional lab) | Global | ⏳ Verify delete (`$0` Always Free) | Pending user check |
| 2026-12-28 | Day 2 | Root MFA + `Admins` group + `daily-admin` IAM user *(optional `DevReaders`/`lab-reader` in Q&A)* | Global | ✅ Keep (`$0` Always Free) · Delete Q&A test user/group | Pending user check |

---

## LeetCode Pattern Tracker (TypeScript)

| Pattern | Easy | Medium | Hard | Confidence (1–5) | Last Problem |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Arrays & Hashing | 0 | 0 | 0 | — | Subarray Sum Equals K (LC #560) *(pending)* |
| Two Pointers | 0 | 0 | 0 | — | Valid Palindrome (LC #125) *(pending)* |
| Sliding Window | 0 | 0 | 0 | — | — |
| Stack / Monotonic Stack | 0 | 0 | 0 | — | — |
| Binary Search | 0 | 0 | 0 | — | — |
| Linked Lists | 0 | 0 | 0 | — | — |
| Trees / Tries | 0 | 0 | 0 | — | — |
| Heaps / Priority Queue | 0 | 0 | 0 | — | — |
| Backtracking | 0 | 0 | 0 | — | — |
| Intervals | 0 | 0 | 0 | — | — |
| Graphs / Union-Find / Topo Sort | 0 | 0 | 0 | — | — |
| Greedy | 0 | 0 | 0 | — | — |
| Dynamic Programming (1D/2D) | 0 | 0 | 0 | — | — |
| Bit Manipulation / Math | 0 | 0 | 0 | — | — |

---

## Weekly Review Log

*Copy this template at the end of each week (or reply `"weekly review"` in Antigravity chat to generate it from your logs).*

```markdown
### Week X — YYYY-MM-DD to YYYY-MM-DD
- **Lessons completed:** AWS ( /7) · React+Next.js ( /7) · Coveo ( /7) · LeetCode ( /7)
- **Biggest win:** 
- **Topics needing review / spaced repetition:** 
- **Micro-projects shipped:** 
- **AWS $0 check:** All lab resources cleaned up? [Yes / No]
- **Focus for next week:** 
```

---

## Quick Mobile Reply Shortcuts

Reply in Antigravity chat anytime (optionally with the track tag, e.g. `[AWS]` or `[LEETCODE]`):
- `"done"` — marks today's lesson completed in the log
- `"<your answer>"` — submits your Quick Check / solution for review and logs it
- `"stuck"` or `"hint"` — records a review marker and sends a simpler breakdown or hint
- `"deeper"` or `"harder"` — saves a note to push the next lesson further
- `"log: <takeaway>"` — records your own takeaway note in the Daily Progress Log
- `"weekly review"` — generates your weekly summary right from this tracker
