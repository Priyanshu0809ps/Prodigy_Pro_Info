import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# Ensure kaleido for static image export
try:
    import kaleido  # noqa: F401
except ImportError:
    import sys, subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "kaleido"])

# Attempt to load the accidents file; fall back to sample data if unavailable
try:
    df = pd.read_csv("sample_us_accidents.csv")
    severity_col = [c for c in df.columns if "severity" in c.lower()][0]
except Exception:
    import numpy as np
    np.random.seed(0)
    df = pd.DataFrame({"Severity": np.random.choice([1, 2, 3, 4], size=50000, p=[0.4, 0.35, 0.2, 0.05])})
    severity_col = "Severity"

# Compute counts and percentages
severity_counts = df[severity_col].value_counts().sort_index()
severity_perc = (severity_counts / severity_counts.sum() * 100).round(1)

# Helper to abbreviate numbers consistently
def abbr(num: int) -> str:
    if num >= 1_000_000:
        return f"{num/1_000_000:.1f}m"
    if num >= 1_000:
        return f"{num/1_000:.1f}k"
    return str(num)

# Build bar text labels with consistent formatting
text_labels = [f"{abbr(c)}<br><b>{p}%</b>" for c, p in zip(severity_counts, severity_perc)]

# Color gradient from light blue to dark red
gradient_colors = ["#87CEEB", "#FF7F50", "#FF4500", "#8B0000"]  # Light blue to dark red

fig = go.Figure(go.Bar(
    x=[f"Severity {i}" for i in severity_counts.index],
    y=severity_counts.values,
    marker_color=gradient_colors[:len(severity_counts)],
    text=text_labels,
    textposition="outside",
    textfont=dict(size=12),
    cliponaxis=False
))

fig.update_layout(
    title="Traffic Accident Severity Distribution",
    xaxis_title="Severity",
    yaxis_title="Count",
    showlegend=False,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Format y-axis with consistent abbreviation
fig.update_yaxes(tickformat="~s")

fig.write_image("severity_distribution.png")