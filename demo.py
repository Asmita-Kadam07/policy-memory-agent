print("\n=== POLICY MEMORY AGENT DEMO ===\n")

print("1️⃣ Searching policy memory...")
exec(open("search/search_policy.py").read())

print("\n2️⃣ Analyzing semantic drift...")
exec(open("analytics/drift_metrics.py").read())

print("\n3️⃣ Computing stability metrics...")
exec(open("analytics/stability_metrics.py").read())

print("\n4️⃣ Generating recommendation...")
exec(open("recommendation/recommend.py").read())

print("\n✅ Demo complete.")
