# OS X-Ray: An OS Failure Diagnosis Lab

OS X-Ray is a lightweight educational simulator for diagnosing three common operating-system failure patterns:

- **Deadlock:** detects circular waiting and compares process termination with rollback.
- **Starvation:** identifies long CPU waiting and compares normal priority scheduling with priority aging.
- **Thrashing:** identifies excessive page faults and compares memory-pressure treatments.
- **CPU Scheduling Lab:** compares FCFS and Round Robin using Gantt charts and waiting-time metrics.
- **Memory Management Lab:** compares FIFO and LRU page replacement with configurable frame count.

The app follows a simple workflow: **create a failure → diagnose it → compare treatments → recommend a cure**.

> This is a controlled simulation, not a real operating-system diagnostic tool.

## Run locally

```bash
python3 -m pip install -r requirements.txt
streamlit run app.py
```

The included local Streamlit configuration disables file watching to keep the lightweight Plotly simulation stable on this machine.

## Built with

Python, Streamlit, and Plotly.

## Project highlight

Instead of showing isolated algorithms, OS X-Ray presents the complete diagnosis journey and uses measured simulation outputs such as work lost, waiting time, completed processes, and page faults to compare recovery strategies.
