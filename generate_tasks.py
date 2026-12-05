import json
import os
import random
import matplotlib.pyplot as plt
import numpy as np

# Folders banayein
os.makedirs("dataset/images", exist_ok=True)

QUARTERS = ["Q1 '24", "Q2 '24", "Q3 '24", "Q4 '24", "Q1 '25", "Q2 '25"]
COMPANIES = [
    "Apex Logistics",
    "Nova Tech",
    "Zenith Retail",
    "Vanguard Energy",
    "Pulse Pharma",
]


def generate_task(task_id):
    company = random.choice(COMPANIES)
    revenue = [random.randint(120, 450) for _ in QUARTERS]  # INR Crores
    margin = [round(random.uniform(8.5, 28.0), 1) for _ in QUARTERS]  # %

    fig, ax1 = plt.subplots(figsize=(9, 5), dpi=150)

    ax1.bar(
        QUARTERS,
        revenue,
        color="#4A90E2",
        alpha=0.75,
        width=0.5,
        label="Revenue (₹ Cr)",
    )
    ax1.set_ylabel("Revenue (in ₹ Crores)", color="#1F4E78", fontweight="bold")
    ax1.set_ylim(0, 550)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    ax2 = ax1.twinx()
    ax2.plot(
        QUARTERS,
        margin,
        color="#D9534F",
        marker="o",
        linewidth=2.5,
        label="Net Margin (%)",
    )
    ax2.set_ylabel("Net Profit Margin (%)", color="#A94442", fontweight="bold")
    ax2.set_ylim(0, 35)

    plt.title(
        f"{company} — Quarterly Revenue vs. Net Profit Margin",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )

    lines_1, labels_1 = ax1.get_legend_handles_labels()
    lines_2, labels_2 = ax2.get_legend_handles_labels()
    ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc="upper left")

    image_filename = f"task_{task_id:03d}.png"
    image_path = os.path.join("dataset/images", image_filename)
    plt.tight_layout()
    plt.savefig(image_path)
    plt.close()

    q_type = task_id % 3

    if q_type == 0:
        max_rev = max(revenue)
        idx = revenue.index(max_rev)
        target_q = QUARTERS[idx]
        ans = margin[idx]
        question = (
            f"In the chart for {company}, identify the quarter with the highest Revenue. "
            f"What was the exact Net Profit Margin (%) in that same quarter? Answer with just the number."
        )
        verification_logic = (
            f"Max revenue is {max_rev} in {target_q}; corresponding margin is {ans}%."
        )

    elif q_type == 1:
        idx = random.randint(0, len(QUARTERS) - 1)
        target_q = QUARTERS[idx]
        exact_profit = round((revenue[idx] * margin[idx]) / 100, 2)
        question = (
            f"For {company} in {target_q}, calculate the approximate Net Profit in ₹ Crores "
            f"using the Revenue (left axis) and Net Profit Margin % (right axis). Round to 2 decimal places."
        )
        ans = exact_profit
        verification_logic = (
            f"Revenue ({revenue[idx]}) * Margin ({margin[idx]}%) / 100 = {ans}"
        )

    else:
        divergent_quarters = []
        for i in range(1, len(QUARTERS)):
            if revenue[i] > revenue[i - 1] and margin[i] < margin[i - 1]:
                divergent_quarters.append(QUARTERS[i])
        ans = ", ".join(divergent_quarters) if divergent_quarters else "None"
        question = (
            f"List all quarters for {company} where Revenue increased compared to the immediately "
            f"preceding quarter, but Net Profit Margin decreased. If none, answer 'None'."
        )
        verification_logic = (
            f"Compared consecutive indices in revenue={revenue} and margin={margin}."
        )

    return {
        "task_id": f"task_{task_id:03d}",
        "image_path": image_path,
        "company": company,
        "raw_data": {"quarters": QUARTERS, "revenue": revenue, "margin": margin},
        "question": question,
        "verified_answer": str(ans),
        "verification_proof": verification_logic,
    }


dataset = [generate_task(i) for i in range(1, 51)]

with open("dataset/tasks_benchmark.json", "w") as f:
    json.dump(dataset, f, indent=4)

print("Success! 50 images aur tasks_benchmark.json generate ho gaye hain.")