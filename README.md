# OS X-Ray: An OS Failure Diagnosis Lab

OS X-Ray is a lightweight educational simulator for diagnosing operating-system failures and synchronization problems:

- **Deadlock:** detects circular waiting and compares process termination with rollback.
- **Starvation:** identifies long CPU waiting and compares normal priority scheduling with priority aging.
- **Memory Management Lab:** compares FIFO and LRU page replacement with configurable frame count.
- **Race Condition Lab:** compares unsafe shared-resource access with mutex protection.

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

Instead of showing isolated algorithms, OS X-Ray presents the complete diagnosis journey and uses measured simulation outputs such as work lost, waiting time, lost updates, page faults, and hit ratio to compare recovery strategies.
## Project Demonstration Video

[Watch the OS X-Ray Demo](https://drive.google.com/drive/folders/1ebncsZ-ElgUytrQhvf_WawlTMRnGoCvW?usp=sharing))
