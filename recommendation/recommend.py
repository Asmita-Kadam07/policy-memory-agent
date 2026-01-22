def recommend_action(psi, cumulative_drift):
    if psi < 0.75:
        return "Policy messaging shows instability. Clarification recommended."
    if cumulative_drift > 0.4:
        return "Policy has diverged significantly from original framing."
    return "Policy messaging remains broadly consistent."

psi = 0.71
cumulative_drift = 0.38

print("🧠 Recommendation:")
print(recommend_action(psi, cumulative_drift))
