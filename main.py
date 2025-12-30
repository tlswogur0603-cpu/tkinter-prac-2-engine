import tkinter as tk 

root = tk.Tk()
root.title("네모움직이기 게임")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack()

rect = canvas.create_rectangle(180, 180, 220, 220, fill="blue")

speed = 20
def move_right(event):
    pos = canvas.coords(rect)
    right_side = pos[2] 

    if right_side < 400:
        canvas.move(rect, speed, 0)
        print("움직이는 중! 현재위치:", right_side)
    else:
        print("벽에 부딪힘! 더 이상 못가요")

def move_left(event):
    pos = canvas.coords(rect)
    left_side = pos[0]

    if left_side > 0:
        canvas.move(rect, -speed, 0)
        print("움직이는 중! 현재위치:", left_side)
    else:
        print("벽에 부딪힘! 더 이상 못가요")

def move_up(event):
    pos = canvas.coords(rect)
    top_side = pos[1]
    
    if top_side > 0:
        canvas.move(rect, 0, -speed)
        print("움직이는 중! 현재위치:", top_side)
    else:
        print("벽에 부딪힘! 더 이상 못가요")

def move_down(event):
    pos = canvas.coords(rect)
    bottom_side = pos[3]

    if bottom_side < 400:
        canvas.move(rect, 0, speed)
        print("움직이는 중! 현재위치:", bottom_side)
    else:
        print("벽에 부딪힘! 더 이상 못가요")

root.bind("<Right>", move_right)
root.bind("<Left>", move_left)
root.bind("<Up>", move_up)
root.bind("<Down>", move_down)

root.mainloop()