
# Austin Chang
# Reaction Time Lab
# Analyze completed trials from the browser experiment.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def main():
    # Look for the CSV in the same folder as this script.
    folder = Path(__file__).resolve().parent
    filename = folder / "reaction_times.csv"

    if not filename.exists():
        print("Could not find reaction_times.csv.")
        print("Download your results and place the CSV next to analysis.py.")
        return

    data = pd.read_csv(filename)
    required_columns = ["trial", "reaction_time_ms"]
    if not all(column in data.columns for column in required_columns):
        print("The CSV must contain trial and reaction_time_ms columns.")
        return
    if data.empty:
        print("The CSV contains no trials. Complete some trials first.")
        return

    # Ensure both columns contain valid numbers.
    for column in required_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    if data[required_columns].isna().any().any():
        print("The CSV contains missing or nonnumeric values.")
        return
    if (data["trial"] <= 0).any() or (data["reaction_time_ms"] <= 0).any():
        print("Trial numbers and reaction times must be positive.")
        return

    if data["trial"].duplicated().any():
        print("The CSV contains repeated trial numbers. Use one session.")
        return

    data = data.sort_values("trial")
    reaction_times = data["reaction_time_ms"]

    # Print descriptive statistics.
    print("REACTION TIME RESULTS")
    print("---------------------")
    print(f"Completed trials: {len(data)}")
    print(f"Mean: {reaction_times.mean():.1f} ms")
    print(f"Median: {reaction_times.median():.1f} ms")
    print(f"Fastest: {reaction_times.min():.1f} ms")
    print(f"Slowest: {reaction_times.max():.1f} ms")

    if len(data) > 1:
        print(f"Standard deviation: {reaction_times.std():.1f} ms")

    # Plot reaction time across completed trials.
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.plot(
        data["trial"],
        reaction_times,
        marker="o",
        color="royalblue",
        label="Completed trial"
    )

    ax.axhline(
        reaction_times.mean(),
        color="darkorange",
        linestyle="--",
        label="Mean reaction time"
    )

    ax.set(
        title="Reaction Time Across Completed Trials",
        xlabel="Completed trial number",
        ylabel="Reaction time (milliseconds)"
    )

    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()

    output = folder / "reaction_time_results.png"
    fig.savefig(output, dpi=150)
    plt.close(fig)

    print(f"\nGraph saved to: {output}")
    print("Lower values indicate faster responses.")
    print("These results describe this session only;")
    print("they do not establish a practice effect or clinical finding.")


if __name__ == "__main__":
    main()
