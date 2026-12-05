# Visual Task Factory: Dual-Axis Financial & Operational Chart Reasoning

## 1. Problem & Real-World Impact
In enterprise finance, supply chain, and executive reporting, decision-makers rely heavily on dual-axis combination charts (e.g., plotting Revenue in ₹ Crores on the left Y-axis alongside Net Profit Margin % on the right Y-axis). When frontier Multimodal AI models are deployed to automate financial analysis, misreading axis scales, confusing grid alignments, or failing at multi-step visual arithmetic can lead to severe financial miscalculations and flawed business decisions.

Our synthetic examples directly represent these real-world challenges by removing clutter-free direct data labels and testing whether models can accurately map bar heights and line markers to their respective Y-axes before performing mathematical reasoning.

## 2. Automated Generation & Independent Verification Pipeline
Our pipeline (`generate_tasks.py`) automatically creates synthetic financial charts, multi-step reasoning questions, and 100% mathematically verified ground-truth answers without relying on any AI model:

1. **Programmatic Data Generation:** The script first generates clean, structured arrays for quarterly Revenue and Net Profit Margin across simulated enterprises.
2. **Deterministic Answer Computation:** Before any image is rendered, exact answers are computed directly from the underlying arrays across three reasoning categories:
   - *Peak Mismatch:* Finding the quarter with maximum revenue and retrieving its corresponding profit margin.
   - *Calculated Net Profit:* Performing cross-axis multiplication ($\text{Revenue} \times \text{Margin \%} / 100$).
   - *Trend Divergence:* Identifying quarters where revenue grew sequentially while profit margin declined.
3. **Chart Rendering:** Using `Matplotlib`, the data is plotted onto high-resolution dual-axis charts with distinct color coding and gridlines. Because answers are derived directly from the source arrays prior to plotting, every task has a 100% verifiable reference answer and proof log.

## 3. Frontier Model Evaluation & Findings
We evaluated a frontier Vision-Language Model on a subset of 10 generated tasks (`evaluation_results.csv`). The model achieved **60% accuracy (6/10)**, revealing three primary failure modes:
- **Axis Scale Confusion:** On complex dual-axis layouts (`task_006`), the model occasionally mapped a data point to the wrong Y-axis scale.
- **Subtle Slope Misses:** In trend divergence tasks (`task_002`), minor downward slopes in the profit margin line were overlooked when accompanied by a large spike in the revenue bar.
- **Gridline Estimation Drift:** In multi-step arithmetic tasks (`task_004`, `task_010`), small visual estimation errors on unlabelled bars compounded during multiplication, resulting in significant deviations from the verified profit figure.

## 4. Repository Structure
- `generate_tasks.py`: Automated Python pipeline for generating synthetic images and verified Q&A.
- `dataset/images/`: 50 synthetic dual-axis chart PNGs (`task_001.png` to `task_050.png`).
- `dataset/tasks_benchmark.json`: Complete benchmark dataset containing raw arrays, questions, verified answers, and verification proofs.
- `evaluation_results.csv`: Model evaluation log and failure mode analysis.