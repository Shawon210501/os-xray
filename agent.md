# OS X-Ray — Project Agent Guide

## Project identity

**Name:** OS X-Ray: An OS Failure Diagnosis Lab  
**Type:** Lightweight educational operating-system failure simulator  
**Owner:** Project owner only  
**Status:** Local development  
**Publishing:** This project is not intended for GitHub or public publication.

## Authorship policy

- Do not add co-author lines to commits.
- Do not add contributor lists, contributor credits, or external author names.
- Do not add a `CONTRIBUTORS` file or a public contribution workflow.
- Keep all project ownership and authorship with the project owner.
- Do not push, publish, or create a remote repository unless the owner explicitly changes this instruction.

## Product goal

OS X-Ray presents the operating system as a patient. The user creates or selects a failure, the tool diagnoses the evidence, compares recovery treatments on a controlled scenario, and recommends the treatment that causes the least damage.

The project is an educational simulation. It does not inspect, control, or diagnose a real operating system.

## Final user flow

```mermaid
flowchart LR
    A[Select OS disease] --> B[Load preset scenario]
    B --> C[Run diagnosis]
    C --> D[Show evidence and severity]
    D --> E[Run treatment A on a copy]
    D --> F[Run treatment B on a copy]
    E --> G[Measure outcome]
    F --> G
    G --> H[Compare treatments]
    H --> I[Recommend least damaging treatment]
    I --> J[Show event log / replay steps]
```

## Scope for the overnight MVP

### Included

- One Streamlit application.
- Three tabs: Deadlock, Starvation, Thrashing.
- CPU Scheduling Lab: FCFS versus Round Robin with a configurable time quantum.
- Memory Management Lab: FIFO versus LRU with a configurable frame count.
- One deterministic preset scenario per disease.
- A diagnosis message with evidence.
- Two treatment outcomes per disease.
- A small measured comparison table and Plotly chart.
- A recommendation based on the comparison.
- A short event log that acts as a replay.
- A clear simulation disclaimer.
- A README explaining the project and how to run it.

### Explicitly excluded

- Real OS processes, threads, or kernel access.
- User-created custom scenarios.
- Database, login, networking, or disk scheduling.
- Dual-core scheduling.
- Race condition feature.
- Advanced animation or complex interactive graph editing.
- Machine learning diagnosis.
- Public GitHub publishing.

## Disease definitions

| Disease | Detection evidence | Treatments | Primary metric |
|---|---|---|---|
| Deadlock | Cycle in the wait-for relationship | Terminate process, rollback process | Work lost |
| Starvation | Process waits beyond a threshold | No aging, priority aging | Maximum waiting time |
| Thrashing | Page-fault rate is too high | Reduce processes, increase RAM | Page faults |
| CPU scheduling | Workload execution order | FCFS, Round Robin | Waiting and turnaround time |
| Page replacement | Repeated page references | FIFO, LRU | Page faults and hit ratio |

## Architecture

```mermaid
flowchart TB
    UI[Streamlit UI: app.py]
    UI --> T1[Deadlock tab]
    UI --> T2[Starvation tab]
    UI --> T3[Thrashing tab]
    UI --> T4[CPU Scheduling Lab]
    UI --> T5[Memory Management Lab]
    T1 --> D[Preset data and deterministic simulation functions]
    T2 --> D
    T3 --> D
    D --> M[Measured metrics]
    M --> C[Comparison table and Plotly chart]
    C --> R[Recommendation and event log]
```

For the overnight version, keeping the logic in one file is intentional. A larger engine package would add structure but slow delivery. The code should still keep each disease in its own function so it can be separated later if needed.

## Screen plan

```text
┌──────────────────────────────────────────────────────────┐
│ 🩺 OS X-Ray                                               │
│ An OS Failure Diagnosis Lab                              │
│ Simulation-only disclaimer                               │
├──────────────────────────────────────────────────────────┤
│ [Deadlock] [Starvation] [Thrashing]                      │
├──────────────────────────────────────────────────────────┤
│ Disease description + preset scenario                    │
│ [Run Diagnosis]                                           │
│                                                          │
│ Diagnosis card: disease / severity / evidence            │
│                                                          │
│ Chart: treatment comparison                              │
│ Table: recovery metrics                                  │
│                                                          │
│ ✅ Recommended treatment                                 │
│ Event log / replay steps                                 │
└──────────────────────────────────────────────────────────┘
```

## Roadmap

### Phase 0 — Project control

- [x] Freeze the small MVP scope.
- [x] Record architecture and authorship rules in this file.
- [x] Keep the project local-only.

### Phase 1 — Working application

- [x] Create the Streamlit app shell.
- [x] Add the shared visual style and disclaimer.
- [x] Add Deadlock diagnosis, comparison, recommendation, and event log.
- [x] Add Starvation diagnosis, comparison, and recommendation.
- [x] Add Thrashing diagnosis, comparison, and recommendation.
- [x] Add FCFS versus Round Robin scheduling lab with Gantt charts.
- [x] Add FIFO versus LRU memory lab with page-fault replay.

### Phase 2 — Verification and polish

- [ ] Launch the app locally and click through all three tabs.
- [ ] Confirm every chart and table renders without errors.
- [ ] Confirm the recommendation matches the best metric.
- [ ] Add screenshots if time permits.
- [ ] Keep the demo path short and reliable.

### Phase 3 — Submission materials

- [x] Add a local README with project introduction and run instructions.
- [ ] Prepare a 2–5 minute demo showing Deadlock in detail.
- [ ] Prepare a technical report using STAR for the main challenges.
- [ ] State clearly that the project is a controlled simulation.
- [ ] Do not publish to GitHub unless explicitly authorized later.

## Acceptance criteria

The MVP is complete when:

1. `streamlit run app.py` starts successfully.
2. All three disease tabs are visible.
3. Each tab can run a diagnosis.
4. Each tab shows evidence for the diagnosis.
5. Each tab compares two treatments.
6. Each tab recommends one treatment with a reason.
7. At least one chart and one table render for each disease.
8. README instructions are accurate.
9. No co-author, contributor, or public-publishing metadata is added.

## Working rules for future changes

- Prefer a small reliable feature over a sophisticated incomplete one.
- Do not expand scope without the owner explicitly asking for it.
- Keep numbers deterministic and explain what each metric measures.
- Never describe this as a real OS diagnostic tool.
- Verify syntax after edits and run the app when dependencies are available.
- Do not create or configure a GitHub remote.
- Do not add co-author or contributor attribution.
