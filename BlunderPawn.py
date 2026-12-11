# Second Engine - BlunderPawn
# BlunderPawn is coded so that it has a 50% chance of playing a random move on the board or a 50% chance of playing slighty normally.

import chess
import random
board = chess.Board()


book = "Resourcebook not configured. Create a file and configure it."
# Piece values
VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0
}

MATE_SCORE = 100000


def legalmoves(board):
    return list(board.legal_moves)


# Evaluate the board from White's perspective
def evaluate(board):

    if board.is_checkmate():
        if board.turn == chess.WHITE:
            return -MATE_SCORE
        else:
            return MATE_SCORE

    if board.is_game_over():
        return 0

    score = 0

    for piece_type, value in VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    return score


# Minimax with alpha-beta pruning
def minimax(board, depth, alpha, beta):

    if depth == 0 or board.is_game_over():
        return evaluate(board)

    # White maximizes, Black minimizes
    maximizing = board.turn == chess.WHITE

    if maximizing:
        best = -999999

        for move in board.legal_moves:
            board.push(move)
            score = minimax(board, depth - 1, alpha, beta)
            board.pop()

            best = max(best, score)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = 999999

        for move in board.legal_moves:
            board.push(move)
            score = minimax(board, depth - 1, alpha, beta)
            board.pop()

            best = min(best, score)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


# Find the best move for whichever color is playing
def best_move(board, depth=3):

    maximizing = board.turn == chess.WHITE

    best_score = -999999 if maximizing else 999999
    chosen_move = None

    for move in board.legal_moves:

        board.push(move)

        score = minimax(
            board,
            depth - 1,
            -999999,
            999999
        )

        board.pop()

        if maximizing:
            if score > best_score:
                best_score = score
                chosen_move = move
        else:
            if score < best_score:
                best_score = score
                chosen_move = move

    return chosen_move
def blunder(board):
    legalmove = []
    for moves in board.legal_moves:
        legalmove.append(moves)
    move = random.choice(legalmove)
    return move
# Main program
print("\n-------[ Welcome to BlunderPawn v1.3 ]------\n")
print("You are: the WHITE pieces.")
print("\nEngine successfully initialized. [0]\n")

print("Press 1 if you would like to view the move SYNTAX (UCI) or 2 to view the resource book.")

notationsyntax = input(">> ")

if notationsyntax == "1":
    print("\nThis engine uses UCI NOTATION.")
    print("Enter the starting square followed by the destination square.")
    print("Example: e2e4\n")
if notationsyntax == "2":
    print(book)
print("The game has: BEGUN\n")

while not board.is_game_over():

    print(board)

    if board.turn == chess.WHITE:

        move_text = input("Chosen Move >> ").strip().lower()

        # UNDO command
        if move_text == "undo":

            if len(board.move_stack) >= 2:
                board.pop()  # Undo engine's move
                board.pop()  # Undo your move
                print("\n[UNDO] Last turn undone!\n")

            elif len(board.move_stack) == 1:
                board.pop()
                print("\n[UNDO] Last move undone!\n")

            else:
                print("\n[UNDO] No moves to undo!\n")

            continue

        try:
            move = chess.Move.from_uci(move_text)

            if move in board.legal_moves:
                board.push(move)
            else:
                print("Detected: ILLEGAL MOVE. Please retry.")

        except ValueError:
            print("Invalid UCI notation. Please retry.")

    else:
        blunderORnot = random.randint(1,2)
        if blunderORnot == 1:
            print("BlunderPawn Rand%")
            blunder(board)
        else:
            move = best_move(board, 3) # <---- !!!

        if move is not None:
            print("ENGINE move >>", move)
            board.push(move)

print("\nGAME OVER")
print("Result:", board.result())
print(board)
