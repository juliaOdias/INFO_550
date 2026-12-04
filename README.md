# Adversarial Search Algorithms: Minimax and MCTS

This Python project investigates whether the relative performance of Minimax and Monte Carlo Tree Search (MCTS) changes between Early Game and Endgame. The games are Othello (Reversi) and Connect Four. The project compares both algorithms using different search depths, MCTS iterations, starting game positions, and evaluation functions.

## Hypotheses and experiments

1. **Early Game performance:** Does MCTS perform better than Minimax during the early stages of a game? Both algorithms are evaluated from the same starting positions, with player assignments swapped.

2. **Endgame performance:** Does Minimax perform better than MCTS during the later stages of a game? Nonterminal positions are generated through seeded random legal moves until approximately 70% board occupancy. Both algorithms are evaluated from the same starting positions, with player assignments swapped.

3. **Search parameters:** How do Minimax search depth and MCTS iterations affect performance? The experiments compare Minimax depths of **2, 3, and 4** against MCTS with **40, 120, 300, and 500 iterations**.

The initial experiment includes **192 matches** across both games and stages, using two starting positions per game and stage.

Score: win = 1, draw = 0.5, loss = 0. The experiments record winners, decision times, random seeds, search parameters, and starting occupancy. Results are saved as CSV files and Matplotlib PNG charts.

**Preliminary results:**
- **Connect Four Early Game:** Minimax 41 wins, MCTS 5 wins, 2 draws.
- **Connect Four Endgame:** Minimax 24 wins, MCTS 24 wins.
- **Othello Early Game:** Minimax 9 wins, MCTS 37 wins, 2 draws.
- **Othello Endgame:** Minimax 21 wins, MCTS 27 wins.

**Extended experiment:**

A second experiment increases the number of starting positions from 2 to 10 per game and stage, with a planned total of **960 matches**. The goal is to evaluate whether the preliminary results remain consistent when more unique starting positions are considered.

The extended experiment results are preserved separately in `parameter_results_test2.csv` and `parameter_results_test2.png`.

### Additional hypotheses

The preliminary results show that Minimax performs better during the Early Game of Connect Four, while MCTS performs better during the Early Game of Othello. Based on these differences, two additional hypotheses were introduced:

4. **Othello mobility:** Minimax may perform worse during the Early Game of Othello because its original evaluation function does not consider player mobility. Adding mobility may improve its performance.

5. **Connect Four tactical threats:** Minimax may perform better in Connect Four because its evaluation function considers potential winning sequences. Removing or improving tactical features may affect its performance.

To investigate these hypotheses, different evaluation functions are compared:

- **Othello:** Baseline and Mobility.
- **Connect Four:** Baseline, No Threats, and Tactical.

The additional experiment is designed to include **200 matches**, using 10 starting positions per game and stage, Minimax depth 3, and 120 MCTS iterations. The same starting positions, player assignments, and random seeds are used across evaluation modes.

The results are saved in `hypothesis_results.csv`.

**Caveat:** The 20% and 70% occupancy thresholds are operational definitions of Early Game and Endgame, not necessarily true strategic stages. Connect Four games may terminate before reaching 70% occupancy, so only qualifying nonterminal positions are used. The initial results are preliminary because only two unique starting positions were evaluated per game and stage. The additional evaluation weights are experimental and have not been optimized. Minimax depth and MCTS iterations do not necessarily represent equivalent computational budgets.

## Algorithms

- **Minimax:** Depth-limited search with Alpha-Beta Pruning and Move Ordering at the root of the search tree. Configurable depths of 2, 3, and 4. The Connect Four evaluation function considers center control and potential winning sequences. The Othello evaluation function uses positional weights and piece differences. Additional evaluation modes allow the investigation of mobility and tactical threats.

- **MCTS:** UCB1 selection, expansion, random rollouts, and backpropagation. Configurable iterations of 40, 120, 300, and 500 per move.

- **RandomAgent:** Selects random legal moves using a configurable seed. Used for baseline demonstrations.

### Additional evaluation functions

**Othello:**

- `baseline`: Original positional weights and piece differences.
- `mobility`: Adds the difference in available legal moves between both players to the original evaluation.

Evaluation = Baseline + 10 * Mobility Difference

**Connect Four:**

- `baseline`: Original center control and potential winning sequences.
- `no_threats`: Removes the evaluation of potential winning sequences while preserving center control.
- `tactical`: Adds immediate winning opportunities to the original evaluation.

Evaluation = Baseline + 100 * Immediate Threat Difference

The original evaluation functions are preserved for comparison.

## How to run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the terminal demonstrations of Random vs Random and Minimax vs MCTS:

```bash
python demo.py
```

Run Minimax vs MCTS experiments:

```bash
python comparisons.py --positions 2 --depths 2 3 4 --iterations 40 120 300 500
```

Run the extended parameter experiment:

```bash
python comparisons.py --positions 10 --depths 2 3 4 --iterations 40 120 300 500
```

Run a small test of the additional hypotheses:

```bash
python -c "from comparisons import run_hypothesis_experiments; run_hypothesis_experiments(positions_count=1, depth=2, iterations=40)"
```

Run the complete additional hypothesis experiment:

```bash
python -c "from comparisons import run_hypothesis_experiments; run_hypothesis_experiments(positions_count=10, depth=3, iterations=120)"
```

Generate additional analysis and visualizations:

```bash
python analysis.py
```

Launch the optional Tkinter interface:

```bash
python visual_arena.py
```

The interface supports three game modes:

- AI vs AI (Minimax vs MCTS).
- Human vs Minimax.
- Human vs MCTS.

Users can select the game, game stage, search parameters, and human player color. The interface also supports starting, pausing, resuming, and resetting matches.

The experiments run independently of the graphical interface.

Parameter experiment results are saved to `parameter_results.csv`, and charts to `parameter_results.png`.

Additional hypothesis results are saved to `hypothesis_results.csv`.

Existing results should be backed up before running new experiments, especially because the additional hypothesis experiment overwrites its previous CSV file.

## Results analysis

The `analysis.py` script generates additional charts to investigate the relationship between search parameters, win rates, execution times, and evaluation functions.

The analysis includes:

- Minimax depth vs win rate.
- Minimax depth vs execution time.
- MCTS iterations vs win rate.
- MCTS iterations vs execution time.
- Othello mobility evaluation comparison.
- Connect Four tactical evaluation comparison.

Win rate is calculated as the percentage of matches won by each algorithm. Draws are included in the total number of matches but are not counted as wins.

Execution time represents the accumulated decision time of each algorithm during a match.

## Project structure

- `problems.py`: NumPy implementations of Connect Four and Othello, including game rules, valid moves, terminal states, and configurable evaluation functions.
- `algorithms.py`: RandomAgent, Minimax with Alpha-Beta Pruning and Move Ordering, and MCTS with UCB1.
- `comparisons.py`: Early Game and Endgame experiments, parameter comparisons, additional hypothesis experiments, execution-time measurements, CSV results, and charts.
- `analysis.py`: Additional results analysis and visualization.
- `demo.py`: Terminal demonstrations of RandomAgent, Minimax, and MCTS using Connect Four and Othello.
- `visual_arena.py`: Optional Tkinter AI vs AI and Human vs AI demonstration.
- `requirements.txt`: Python dependencies.
- `parameter_results.csv`: Parameter experiment results.
- `parameter_results.png`: Matplotlib visualization of the parameter results.
- `parameter_results_test2.csv`: Extended parameter experiment results.
- `parameter_results_test2.png`: Matplotlib visualization of the extended experiment.
- `hypothesis_results.csv`: Additional hypothesis experiment results.
- `minimax_depth_win_rate.png`: Minimax depth and win rate comparison.
- `minimax_depth_time.png`: Minimax depth and execution time comparison.
- `mcts_iterations_win_rate.png`: MCTS iterations and win rate comparison.
- `mcts_iterations_time.png`: MCTS iterations and execution time comparison.
- `othello_hypothesis.png`: Othello evaluation function comparison.
- `connect_four_hypothesis.png`: Connect Four evaluation function comparison.

**Author:** Julia Dias — University of Arizona, Artificial Intelligence Project