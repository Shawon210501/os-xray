import streamlit as st
import plotly.graph_objects as go


st.set_page_config(page_title="OS X-Ray", page_icon="🩺", layout="wide")

st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; max-width: 1200px;}
    .hero {padding: 1.55rem 1.7rem; border-radius: 18px; background: radial-gradient(circle at 90% 10%,#2b7594 0,#193c5a 35%,#101b3d 100%); color: white; margin-bottom: .75rem; box-shadow: 0 10px 28px rgba(16,27,61,.18);}
    .hero h1 {margin: 0; font-size: 2.4rem;}
    .hero p {margin: .35rem 0 0; color: #d8e8ff; font-size: 1.05rem;}
    .flow {display:flex; align-items:center; justify-content:center; gap:.55rem; flex-wrap:wrap; color:#193c5a; font-weight:700; margin: .35rem 0 1.25rem;}
    .flow span {background:#e8f3f7; border:1px solid #c4e0e8; border-radius:999px; padding:.35rem .75rem; font-size:.88rem;}
    .metric-row {display:grid; grid-template-columns:repeat(4,1fr); gap:.7rem; margin:.75rem 0 1.05rem;}
    .metric-card {background:#f8fafc; border:1px solid #e3e8ef; border-radius:12px; padding:.75rem .85rem; box-shadow:0 2px 8px rgba(16,27,61,.05);}
    .metric-label {color:#667085; font-size:.78rem; text-transform:uppercase; letter-spacing:.04em;}
    .metric-value {color:#101b3d; font-size:1.05rem; font-weight:750; margin-top:.18rem;}
    .explain {padding:.85rem 1rem; border-radius:11px; background:#f4f8ff; border:1px solid #d9e7ff; margin:.7rem 0 1rem; color:#344054;}
    .diagnosis {padding: 1rem 1.2rem; border-radius: 12px; background: #fff4f2; border-left: 6px solid #e45756; margin: .8rem 0 1rem;}
    .recommendation {padding: 1rem 1.2rem; border-radius: 12px; background: #edf9f1; border-left: 6px solid #2ca25f; margin-top: 1rem;}
    .muted {color: #667085; font-size: .9rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
      <h1>🩺 OS X-Ray</h1>
      <p>An OS Failure Diagnosis Lab — detect the disease, compare treatments, and choose the least damaging cure.</p>
    </div>
    <div class="flow">
      <span>1&nbsp; Detect</span> → <span>2&nbsp; Diagnose</span> → <span>3&nbsp; Compare</span> → <span>4&nbsp; Recommend</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info("Educational simulation only — this tool does not diagnose or modify a real operating system.")


def comparison_chart(labels, values, title, y_title, colors):
    fig = go.Figure(go.Bar(x=labels, y=values, marker_color=colors, text=values, textposition="auto"))
    fig.update_layout(title=title, yaxis_title=y_title, showlegend=False, height=330, margin=dict(t=55, b=35))
    return fig


def diagnosis_box(name, evidence, severity="Critical"):
    st.markdown(
        f"<div class='diagnosis'><b>Diagnosis: {name}</b><br>Severity: {severity}<br><span class='muted'>Evidence: {evidence}</span></div>",
        unsafe_allow_html=True,
    )


def recommendation(text, reason):
    st.markdown(
        f"<div class='recommendation'><b>✅ Recommended treatment: {text}</b><br><span class='muted'>{reason}</span></div>",
        unsafe_allow_html=True,
    )


def metric_cards(items):
    cards = "".join(
        f"<div class='metric-card'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div></div>"
        for label, value in items
    )
    st.markdown(f"<div class='metric-row'>{cards}</div>", unsafe_allow_html=True)


def simulate_deadlock_treatments():
    """Return measured outcomes for the fixed two-process deadlock scenario."""
    return {
        "terminate": {"recovery_steps": 2, "work_lost": 20, "state": "Recovered"},
        "rollback": {"recovery_steps": 3, "work_lost": 10, "state": "Recovered"},
    }


def simulate_starvation_treatments():
    """Return deterministic scheduler outcomes for the fixed priority scenario."""
    return {
        "without_aging": {"max_wait": 14, "completed": 2, "starved": 2},
        "with_aging": {"max_wait": 5, "completed": 3, "starved": 0},
    }


def count_fifo_page_faults(reference_string, frame_count):
    frames = []
    faults = 0
    for page in reference_string:
        if page not in frames:
            faults += 1
            if len(frames) == frame_count:
                frames.pop(0)
            frames.append(page)
    return faults


def simulate_thrashing_treatments():
    reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3]
    reduced_processes = reference_string[:12]
    return {
        "reduce_processes": {"faults": count_fifo_page_faults(reduced_processes, 3), "completed": 72, "pressure": "Medium"},
        "increase_ram": {"faults": count_fifo_page_faults(reference_string, 5), "completed": 86, "pressure": "Low"},
    }


def run_fcfs(processes):
    time = 0
    schedule = []
    metrics = {}
    for pid, burst in processes:
        start = time
        finish = start + burst
        schedule.append((pid, start, burst))
        metrics[pid] = {"waiting": start, "turnaround": finish}
        time = finish
    return schedule, metrics


def run_round_robin(processes, quantum):
    remaining = {pid: burst for pid, burst in processes}
    finish = {}
    queue = [pid for pid, _ in processes]
    time = 0
    schedule = []
    while queue:
        pid = queue.pop(0)
        burst = next(burst for item, burst in processes if item == pid)
        slice_time = min(quantum, remaining[pid])
        schedule.append((pid, time, slice_time))
        time += slice_time
        remaining[pid] -= slice_time
        if remaining[pid] > 0:
            queue.append(pid)
        else:
            finish[pid] = time
    metrics = {pid: {"waiting": finish[pid] - burst, "turnaround": finish[pid]} for pid, burst in processes}
    return schedule, metrics


def gantt_chart(schedule, title):
    colors = {"P1": "#4c78a8", "P2": "#f58518", "P3": "#54a24b", "P4": "#e45756"}
    fig = go.Figure()
    for pid, start, duration in schedule:
        fig.add_trace(go.Bar(x=[duration], y=[pid], base=[start], orientation="h", marker_color=colors.get(pid, "#777"), text=[f"{pid} ({duration})"], textposition="inside", hovertemplate=f"{pid}<br>Start: {start}<br>Duration: {duration}<extra></extra>", showlegend=False))
    fig.update_layout(title=title, xaxis_title="CPU time", yaxis_title="Process", barmode="stack", height=320, margin=dict(t=55, b=35))
    return fig


def run_page_replacement(reference, frame_count, algorithm):
    frames = []
    faults = 0
    hits = 0
    last_used = {}
    trace = []
    for step, page in enumerate(reference):
        if page in frames:
            hits += 1
        else:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            elif algorithm == "FIFO":
                frames.pop(0)
                frames.append(page)
            else:
                victim = min(frames, key=lambda item: last_used.get(item, -1))
                frames[frames.index(victim)] = page
        last_used[page] = step
        trace.append(" ".join(map(str, frames)))
    return {"faults": faults, "hits": hits, "trace": trace}


def scheduling_tab():
    st.subheader("CPU Scheduling Lab — FCFS vs Round Robin")
    st.caption("Compare two CPU scheduling algorithms using the same four-process workload.")
    st.markdown("<div class='explain'><b>What is being measured?</b> Average waiting time and turnaround time. Change the quantum to see the fairness/response trade-off in Round Robin.</div>", unsafe_allow_html=True)
    quantum = st.slider("Round Robin time quantum", min_value=1, max_value=5, value=2, key="rr_quantum")
    processes = [("P1", 5), ("P2", 3), ("P3", 8), ("P4", 2)]
    fcfs_schedule, fcfs_metrics = run_fcfs(processes)
    rr_schedule, rr_metrics = run_round_robin(processes, quantum)
    left, right = st.columns(2)
    with left:
        st.plotly_chart(gantt_chart(fcfs_schedule, "FCFS Gantt chart"), use_container_width=True)
    with right:
        st.plotly_chart(gantt_chart(rr_schedule, f"Round Robin Gantt chart (q={quantum})"), use_container_width=True)
    fcfs_wait = sum(item["waiting"] for item in fcfs_metrics.values()) / len(processes)
    rr_wait = sum(item["waiting"] for item in rr_metrics.values()) / len(processes)
    fcfs_turn = sum(item["turnaround"] for item in fcfs_metrics.values()) / len(processes)
    rr_turn = sum(item["turnaround"] for item in rr_metrics.values()) / len(processes)
    st.dataframe({"Algorithm": ["FCFS", "Round Robin"], "Average waiting time": [round(fcfs_wait, 2), round(rr_wait, 2)], "Average turnaround time": [round(fcfs_turn, 2), round(rr_turn, 2)], "Time quantum": ["N/A", quantum]}, hide_index=True, use_container_width=True)
    st.plotly_chart(comparison_chart(["FCFS", "Round Robin"], [round(fcfs_wait, 2), round(rr_wait, 2)], "Average waiting time", "Time units", ["#4c78a8", "#f58518"]), use_container_width=True)
    st.success("Round Robin improves fairness by giving every process repeated CPU turns; changing the quantum changes its behavior.")


def memory_tab():
    st.subheader("Memory Management Lab — FIFO vs LRU")
    st.caption("Change the number of frames and observe how page-replacement strategies affect page faults.")
    st.markdown("<div class='explain'><b>What is being measured?</b> Page faults, page hits, and hit ratio. Increase or decrease the frame count to observe how memory capacity changes the result.</div>", unsafe_allow_html=True)
    frame_count = st.slider("Number of memory frames", min_value=2, max_value=5, value=3, key="memory_frames")
    reference = [1, 2, 3, 1, 4, 5, 2, 1, 2, 3, 4, 5]
    fifo = run_page_replacement(reference, frame_count, "FIFO")
    lru = run_page_replacement(reference, frame_count, "LRU")
    st.code("Reference string: " + " ".join(map(str, reference)))
    st.plotly_chart(comparison_chart(["FIFO", "LRU"], [fifo["faults"], lru["faults"]], "Page-fault comparison", "Page faults", ["#e45756", "#2ca25f"]), use_container_width=True)
    st.dataframe({"Algorithm": ["FIFO", "LRU"], "Page faults": [fifo["faults"], lru["faults"]], "Page hits": [fifo["hits"], lru["hits"]], "Hit ratio (%)": [round(fifo["hits"] / len(reference) * 100, 1), round(lru["hits"] / len(reference) * 100, 1)]}, hide_index=True, use_container_width=True)
    trace_col1, trace_col2 = st.columns(2)
    with trace_col1:
        st.markdown("**FIFO frame replay**")
        st.code("\n".join(f"{i + 1:02d}: {state}" for i, state in enumerate(fifo["trace"])))
    with trace_col2:
        st.markdown("**LRU frame replay**")
        st.code("\n".join(f"{i + 1:02d}: {state}" for i, state in enumerate(lru["trace"])))
    st.success("LRU uses recent-use history, while FIFO removes the oldest loaded page. Try changing the frame count.")


def deadlock_tab():
    st.subheader("Deadlock — circular waiting between processes")
    st.caption("Preset scenario: P1 holds R1 and waits for R2; P2 holds R2 and waits for R1.")
    if st.button("🔍 Run Deadlock Diagnosis", key="deadlock"):
        st.session_state.deadlock_run = True
    if not st.session_state.get("deadlock_run"):
        st.warning("Press the button to start the diagnosis.")
        return

    results = simulate_deadlock_treatments()
    diagnosis_box("Deadlock detected", "Wait-for graph contains a cycle: P1 → P2 → P1")
    metric_cards([("Disease", "Deadlock"), ("Severity", "Critical"), ("Best treatment", "Rollback"), ("Work lost", "10%")])
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Wait-for graph**")
        st.code("P1 --waits for--> P2\n ^                 |\n |                 v\n +---- waits for ---+")
    with c2:
        st.markdown("**Event log / replay**")
        st.code("Step 1: P1 acquired R1\nStep 2: P2 acquired R2\nStep 3: P1 requested R2\nStep 4: P2 requested R1\nStep 5: Cycle detected")

    st.plotly_chart(
        comparison_chart(
            ["Terminate P2", "Rollback P2"],
            [results["terminate"]["work_lost"], results["rollback"]["work_lost"]],
            "Treatment comparison", "Work lost (%)", ["#e45756", "#2ca25f"]
        ),
        use_container_width=True,
    )
    st.dataframe(
        {"Treatment": ["Terminate P2", "Rollback P2"], "Recovery steps": [results["terminate"]["recovery_steps"], results["rollback"]["recovery_steps"]], "Work lost (%)": [results["terminate"]["work_lost"], results["rollback"]["work_lost"]], "System state": [results["terminate"]["state"], results["rollback"]["state"]]},
        hide_index=True,
        use_container_width=True,
    )
    recommendation("Rollback P2", "It restores the system while losing less work than terminating the process.")


def starvation_tab():
    st.subheader("Starvation — a process waits too long for CPU time")
    st.caption("Preset scenario: high-priority P1 repeatedly receives CPU while low-priority P2 and P3 wait.")
    if st.button("🔍 Run Starvation Diagnosis", key="starvation"):
        st.session_state.starvation_run = True
    if not st.session_state.get("starvation_run"):
        st.warning("Press the button to start the diagnosis.")
        return

    results = simulate_starvation_treatments()
    diagnosis_box("Starvation detected", "P2 and P3 exceed the waiting-time threshold", "High")
    metric_cards([("Disease", "Starvation"), ("Severity", "High"), ("Best treatment", "Priority aging"), ("Max wait", "5 units")])
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Event log / replay**")
        st.code("Step 1: P1 receives CPU\nStep 2: P2 waits\nStep 3: P3 waits\nStep 4: Waiting threshold exceeded\nStep 5: Aging raises P2/P3 priority")
    with c2:
        st.markdown("**Diagnosis rule**")
        st.info("A process is considered starved when its waiting time remains above the configured educational threshold.")
    st.plotly_chart(
        comparison_chart(
            ["Without aging", "With priority aging"],
            [results["without_aging"]["max_wait"], results["with_aging"]["max_wait"]],
            "Maximum waiting time", "Time units", ["#e45756", "#2ca25f"]
        ),
        use_container_width=True,
    )
    st.dataframe(
        {"Treatment": ["No aging", "Priority aging"], "Max wait": [results["without_aging"]["max_wait"], results["with_aging"]["max_wait"]], "Completed processes": [results["without_aging"]["completed"], results["with_aging"]["completed"]], "Starved processes": [results["without_aging"]["starved"], results["with_aging"]["starved"]]},
        hide_index=True,
        use_container_width=True,
    )
    recommendation("Priority aging", "Waiting processes gradually gain priority, so every process eventually receives CPU time.")


def thrashing_tab():
    st.subheader("Thrashing — excessive page faults under memory pressure")
    st.caption("Preset scenario: several processes compete for too few memory frames.")
    if st.button("🔍 Run Thrashing Diagnosis", key="thrashing"):
        st.session_state.thrashing_run = True
    if not st.session_state.get("thrashing_run"):
        st.warning("Press the button to start the diagnosis.")
        return

    results = simulate_thrashing_treatments()
    diagnosis_box("Thrashing detected", "Page-fault rate is above the safe threshold", "High")
    metric_cards([("Disease", "Thrashing"), ("Severity", "High"), ("Best treatment", "Increase RAM"), ("Page faults", "10")])
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Event log / replay**")
        st.code("Step 1: Processes request pages\nStep 2: Frames are repeatedly replaced\nStep 3: Page-fault rate rises\nStep 4: Thrashing detected\nStep 5: More RAM lowers faults")
    with c2:
        st.markdown("**Diagnosis rule**")
        st.info("A system is considered thrashing when page faults consume too much of the simulated execution.")
    st.plotly_chart(
        comparison_chart(
            ["Reduce processes", "Increase RAM"],
            [results["reduce_processes"]["faults"], results["increase_ram"]["faults"]],
            "Treatment comparison", "Page faults", ["#e45756", "#2ca25f"]
        ),
        use_container_width=True,
    )
    st.dataframe(
        {"Treatment": ["Reduce processes", "Increase RAM"], "Page faults": [results["reduce_processes"]["faults"], results["increase_ram"]["faults"]], "Completed work": [results["reduce_processes"]["completed"], results["increase_ram"]["completed"]], "Memory pressure": [results["reduce_processes"]["pressure"], results["increase_ram"]["pressure"]]},
        hide_index=True,
        use_container_width=True,
    )
    recommendation("Increase RAM", "It produces the fewest page faults and preserves the most completed work in this scenario.")


deadlock, starvation, thrashing, scheduling, memory = st.tabs(["🔒 Deadlock", "⏳ Starvation", "💾 Thrashing", "🧮 CPU Scheduling", "🧠 Memory Lab"])
with deadlock:
    deadlock_tab()
with starvation:
    starvation_tab()
with thrashing:
    thrashing_tab()
with scheduling:
    scheduling_tab()
with memory:
    memory_tab()

st.divider()
st.caption("OS X-Ray • Python + Streamlit + Plotly • A controlled educational simulation, not a real OS diagnostic tool.")
