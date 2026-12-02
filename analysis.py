import csv
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def load_results(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def calculate_win_rate(rows, algorithm):
    if not rows:
        return np.nan
    wins = sum(
        row["winner"] == algorithm
        for row in rows
    )
    return 100 * wins / len(rows)

def plot_parameter_effect(
        rows, parameter, algorithm, metric):
    values = sorted({
        int(row[parameter])
        for row in rows
    })
    plt.figure(figsize=(9, 6))
    for game in ["Connect Four", "Othello"]:
        for stage in ["Early", "Endgame"]:
            results = []
            for value in values:
                subset = [
                    row for row in rows
                    if row["game"] == game
                    and row["stage"] == stage
                    and int(row[parameter]) == value
                ]
                if metric == "win_rate":
                    result = calculate_win_rate(
                        subset, algorithm
                    )
                else:
                    time_column = (
                        "minimax_time"
                        if algorithm == "Minimax"
                        else "mcts_time"
                    )
                    result = (
                        np.mean([
                            float(row[time_column])
                            for row in subset
                        ])
                        if subset else np.nan
                    )
                results.append(result)

            plt.plot(
                values,
                results,
                marker="o",
                label=f"{game} - {stage}"
            )

    plt.xlabel(parameter.capitalize())

    if metric == "win_rate":
        plt.ylabel("Win Rate (%)")
        plt.ylim(0, 100)
    else:
        plt.ylabel("Mean Time per Match (seconds)")
    plt.title(
        f"{algorithm}: {parameter} vs {metric}"
    )
    plt.xticks(values)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    filename = (
        f"{algorithm.lower()}_"
        f"{parameter}_{metric}.png"
    )

    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"Saved {filename}")

def plot_hypothesis_results(rows):
    for game in ["Connect Four", "Othello"]:
        modes = list(dict.fromkeys(
            row["evaluation_mode"]
            for row in rows
            if row["game"] == game
        ))
        if not modes:
            continue
        x = np.arange(len(modes))
        width = 0.35
        plt.figure(figsize=(8, 5))
        for index, stage in enumerate(
                ["Early", "Endgame"]):
            rates = []
            for mode in modes:
                subset = [
                    row for row in rows
                    if row["game"] == game
                    and row["stage"] == stage
                    and row["evaluation_mode"] == mode
                ]
                rates.append(
                    calculate_win_rate(
                        subset, "Minimax"
                    )
                )

            bars = plt.bar(
                x + (index - 0.5) * width,
                rates,
                width,
                label=stage
            )

            plt.bar_label(bars, fmt="%.1f%%")

        plt.xticks(x, modes)
        plt.ylabel("Minimax Win Rate (%)")
        plt.ylim(0, 110)
        plt.title(f"{game}: Evaluation Functions")
        plt.legend()
        plt.tight_layout()

        filename = (
            game.lower().replace(" ", "_")
            + "_hypothesis.png"
        )
        plt.savefig(filename, dpi=150)
        plt.close()
        print(f"Saved {filename}")

def main():
    if Path("parameter_results.csv").exists():
        rows = load_results(
            "parameter_results.csv"
        )
        for metric in ["win_rate", "time"]:
            plot_parameter_effect(
                rows,
                "depth",
                "Minimax",
                metric
            )
            plot_parameter_effect(
                rows,
                "iterations",
                "MCTS",
                metric
            )

    if Path("hypothesis_results.csv").exists():
        rows = load_results(
            "hypothesis_results.csv"
        )
        plot_hypothesis_results(rows)

if __name__ == "__main__":
    main()