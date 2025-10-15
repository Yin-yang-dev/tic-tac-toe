import math
import random

def check_winner(board):
    """Return 'X' or 'O' if there is a winner, 'Draw' if board full, or None otherwise."""
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] in ("X","O"):
            return board[a]
    # draw if no numeric placeholders left
    if all(cell in ("X","O") for cell in board):
        return 'Draw'
    return None

def main():
    comp_possible_moves = ("0", "1", "2", "3", "4", "5", "6", "7", "8")
    board = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]
    #if board[0] == "0":
        #print(f"is 0 in the list: {"0" in board}")
    # print board as 3x3 grid
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    player_move(board, comp_possible_moves)


def player_move(board, comp_possible_moves):
    while True:
        try:
            idx = int(input("please put in your move from 0 to 8: "))
        except ValueError:
            print("please put a valid number")
            continue
        if idx < 0 or idx > 8:
            print("please put a valid number")
            continue
        if board[idx] in ("X", "O"):
            print("already taken")
            continue
        else:
            board[idx] = "X"
            # print board as 3x3 grid
            print(f"{board[0]} | {board[1]} | {board[2]}")
            print("---------")
            print(f"{board[3]} | {board[4]} | {board[5]}")
            print("---------")
            print(f"{board[6]} | {board[7]} | {board[8]}")
            result = check_winner(board)
            if result == 'X':
                print('Player X wins!')
                return
            if result == 'Draw':
                print('Draw!')
                return
            comp_move(board, comp_possible_moves)

def comp_move(board, comp_possible_moves):
    while True:
        try:
            idx =  comp_play = random.randint(0,len(comp_possible_moves)-1)
            print(comp_play)
        except ValueError:
            print("please put a valid number")
            comp_move(board, comp_possible_moves)
            continue
        if idx < 0 or idx > 8:
            print("please put a valid number")
            comp_move(board, comp_possible_moves)
            continue
        if board[idx] in ("X", "O"):
            print("already taken")
            comp_move(board, comp_possible_moves)
            continue
        board[idx] = "O"
        # print board as 3x3 grid
        print(f"{board[0]} | {board[1]} | {board[2]}")
        print("---------")
        print(f"{board[3]} | {board[4]} | {board[5]}")
        print("---------")
        print(f"{board[6]} | {board[7]} | {board[8]}")
        result = check_winner(board)
        if result == 'O':
            print('Computer O wins!')
            return
        if result == 'Draw':
            print('Draw!')
            return
        player_move(board, comp_possible_moves)
    
    



if __name__ == "__main__":
    main()