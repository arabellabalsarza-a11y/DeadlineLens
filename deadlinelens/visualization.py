"""Optional Matplotlib charts for the academic workload analyzer."""


def plot_workload_by_subject(analyzer, pending_only=False):
    """Return a horizontal bar chart of estimated hours per subject."""
    import matplotlib.pyplot as plt

    workload = analyzer.get_workload_by_subject(pending_only)
    fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
    if workload:
        bars = ax.barh(list(workload), list(workload.values()))
        ax.invert_yaxis()
        ax.bar_label(bars, fmt="%g h", padding=5)
        ax.set_xlim(0, max(workload.values()) * 1.2 or 1)
    else:
        ax.text(0.5, 0.5, "No tasks to display", ha="center", transform=ax.transAxes)
    ax.set_xlabel("Estimated hours")
    ax.set_title("Remaining workload by subject" if pending_only else "Total estimated workload by subject")
    return fig


def plot_completion_status(analyzer):
    """Return a pie chart showing completed and pending tasks."""
    import matplotlib.pyplot as plt

    summary = analyzer.generate_summary()
    counts = [summary["completed_tasks"], summary["pending_tasks"]]
    fig, ax = plt.subplots(figsize=(6, 4.5), layout="constrained")
    if sum(counts):
        ax.pie(counts, labels=[f"Completed ({counts[0]})", f"Pending ({counts[1]})"],
               autopct="%1.0f%%", startangle=90)
    else:
        ax.text(0.5, 0.5, "No tasks to display", ha="center", transform=ax.transAxes)
        ax.set_axis_off()
    ax.set_title("Task completion status")
    return fig


def plot_deadline_workload(analyzer):
    """Return a bar chart of pending hours grouped by deadline."""
    import matplotlib.pyplot as plt

    workload = analyzer.get_workload_by_date(pending_only=True)
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    if workload:
        labels = [day.strftime("%b %d, %Y") for day in workload]
        bars = ax.bar(labels, list(workload.values()))
        ax.bar_label(bars, fmt="%g h", padding=4)
        ax.set_ylim(0, max(workload.values()) * 1.2 or 1)
        ax.tick_params(axis="x", rotation=20)
    else:
        ax.text(0.5, 0.5, "No pending tasks", ha="center", transform=ax.transAxes)
    ax.set_ylabel("Estimated pending hours")
    ax.set_xlabel("Deadline (not a scheduled study date)")
    ax.set_title("Pending workload by deadline")
    ax.text(0.99, 0.98, f"As of {analyzer.as_of}", transform=ax.transAxes,
            ha="right", va="top", fontsize=9)
    return fig
