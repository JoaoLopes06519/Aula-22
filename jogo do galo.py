from tkinter import *
from tkinter import messagebox


def verificar_vitorias():
    vitorias=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for v in vitorias:
        if board[v[0]] == board[v[1]] == board[v[2]] != "":
            return True
    return False
def clica_botao(x):
    global jogador_atual
    if board[x] == "":
        board[x] = jogador_atual
        botoes[x].config(text=jogador_atual)
        if verificar_vitorias() == True:
            messagebox.showinfo("Fim do jogo", f"O jogador {jogador_atual} venceu")
            reset()
        elif "" not in board:
            messagebox.showinfo("Fim de jogo","Empate")
            reset()
        else:
            jogador_atual = "O" if jogador_atual == "X" else "X"

def reset():
    global jogador_atual

    jogador_atual = "X"
    for i in range(9):
        board[i] = ""
        botoes[i].config(text="")
roof = Tk()
roof.title("Jogo do Galo")
board = [""] * 9
botoes = []
jogador_atual = "X"
for i in range(9):
    btn = Button(roof, text="", width=20, height=10,command= lambda x=i: clica_botao(x))
    btn.grid(row=i//3, column=i%3)
    botoes.append(btn)

roof.mainloop()
