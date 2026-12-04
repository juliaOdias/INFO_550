
from problems import ConnectFour, Othello
from algorithms import RandomAgent, MinimaxAgent, MCTSAgent

def play_game(game, game_name, agent1, agent2, name1, name2):
    agents = {
        1: agent1,
        -1: agent2
    }
    names = {
        1: name1,
        -1: name2
    }

    print(f"\n=== {game_name}: {name1} vs {name2} ===")

    moves = 0
    max_moves = 100

    while game.check_winner() is None and moves < max_moves:
        player = game.current_player
        move = agents[player].choose_move(game)

        if move is None:
            if isinstance(game, Othello):
                print(f"{names[player]} (Player {player}) passes")
                game.make_move(None)
                moves += 1
                continue
            break

        print(f"\n{names[player]} (Player {player}) chooses {move}")
        game.make_move(move)
        game.print_board()
        moves += 1

    print("\nFinal result for", game_name)

    winner = game.check_winner()

    if winner == 0:
        print("Draw")
    elif winner is None:
        print("Game stopped before completion")
    else:
        print(f"Winner: {names[winner]} (Player {winner})")


if __name__ == "__main__":
    play_game(
        ConnectFour(),
        "Connect Four",
        RandomAgent(seed=10),
        RandomAgent(seed=20),
        "Random",
        "Random"
    )

    play_game(
        ConnectFour(),
        "Connect Four",
        MinimaxAgent(max_depth=3),
        MCTSAgent(iterations=120, seed=42),
        "Minimax",
        "MCTS"
    )

    play_game(
        Othello(),
        "Othello",
        MinimaxAgent(max_depth=3),
        MCTSAgent(iterations=120, seed=42),
        "Minimax",
        "MCTS"
    )