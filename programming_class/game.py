import tkinter as tk

root=tk.Tk() #makes the main window called root
root.title("Tic Tac Toe") #title

COLOURS = {"X": "#1f6feb", "O": "#d1242f"}
WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]

board = [""] * 9
player = "X"
cells=[]

def winner():
    for a, b, c in WINS:
        if board[a]==board[b]==board[c]!="":
            return (a, b, c)

        return None

def clicked(i):
    global player
    if board[i] != "" or winner():
        return
    board[i] = player
    cells[i].config(text=player, fg=COLOURS[player])
    line=winner()

    if line:
        status.config(text=f"{player} has won")
        for j in line:
            cells[j].config(bg="green")

    elif "" not in board:
        player = "O" if player == "X" else "X"
        status.config(text="Draw")
    else:
        player="O" if player=="X" else "X"
        status.config(text=f"{player}'s turn")

for i in range(9):
    cell=tk.Label(root, text="", font=("Helvetica", 44, "bold"),
               width=3, height=1, bg="white", relief="ridge", borderwidth=2)

    cell.grid(row=i//3, column=i%3, padx=1, pady=3)
    cell.bind("<Button-1>", lambda event, i=i:clicked(i))
    cells.append(cell)

status=tk.Label(root, text="x starts", font=("Helvetica, 18")) #first argument is its parent
status.grid(row=4, column=1, padx=20, pady=20) #geometry manager



root.mainloop() #starts the event loop and does not return until window closed
