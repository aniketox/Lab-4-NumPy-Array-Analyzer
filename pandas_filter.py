import pandas as pd

n = int(input())
records = []

for _ in range(n):
    name, marks, attendance = input().split()
    records.append({
        "name": name,
        "marks": int(marks),
        "attendance": int(attendance)
    })

df = pd.DataFrame(records)

# A student is eligible when marks >= 60 and attendance >= 75
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

# Sort by marks descending, then name alphabetically
eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(f"{row['name']} {row['marks']} {row['attendance']}")

print(f"Total Eligible: {len(eligible)}")
