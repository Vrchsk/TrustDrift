# TrustDrift

TrustDrift is a behavior-based insider risk analysis system designed to detect
gradual trust degradation in legitimate users by analyzing access patterns over time.
Unlike traditional cybersecurity tools that focus on explicit attacks, TrustDrift
models subtle behavioral drift that often precedes insider incidents.

## Problem Statement
Most security systems assume that trusted users remain trustworthy unless a clear
policy violation or attack is detected. In real-world environments, insider threats
often emerge gradually through small behavioral deviations such as unusual access
times, increased resource usage, or repeated authentication failures. These changes
are frequently overlooked by rule-based systems.

## Solution
TrustDrift analyzes historical access behavior to establish a baseline for each user
and compares it with recent activity to measure trust drift. By quantifying deviations
from normal behavior, the system identifies potential insider risk before critical
damage occurs.

## Key Features
- User-wise behavioral baseline modeling
- Trust drift scoring based on deviation analysis
- Risk categorization (Low, Medium, High)
- Explainable output highlighting reasons for risk escalation
- Analyst-oriented dashboard for security monitoring

## Cybersecurity Focus
TrustDrift aligns with modern **Zero Trust** and **Insider Threat Management**
principles by shifting focus from attack detection to behavior monitoring. It treats
trust as a dynamic attribute rather than a static assumption.

## Technical Approach
- Structured access logs are analyzed per user
- Statistical averages establish normal behavior
- Recent activity is compared against historical baselines
- Risk scores are computed using weighted deviation rules
- Results are presented in an interactive analytics dashboard

## Use Cases
- Insider threat detection in organizations
- Security Operations Center (SOC) analysis
- Monitoring privileged user behavior
- Early warning system for trust erosion
- Academic and research-oriented cybersecurity studies

## Tech Stack
- Python
- Streamlit
- Pandas

## Ethical Considerations
TrustDrift is designed as a decision-support tool. Risk scores indicate behavioral
anomalies, not malicious intent. Human review and organizational context should always
be applied before taking any action based on system output.

## Future Enhancements
- Time-series trend visualization per user
- Adaptive risk thresholds
- Role-based behavior comparison
- Exportable audit and compliance reports
- Integration with real-time log sources