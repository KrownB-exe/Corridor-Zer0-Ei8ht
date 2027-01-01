import random
from pathlib import Path
from tkinter import *

from PIL import Image, ImageTk

counter = 0

def start_game():
    global bild_bg_room1, bild_bg_room2, bild_bg_room3, bild_bg_room4, bild_bg_room5, bild_bg_room6, bild_bg_room7
    global bild_bg_room8, bild_bg_room9, bild_bg_room10, bild_bg_room11, bild_bg_on_floor_x, b_go, rooms, r
    b_start.place_forget()

    bild_pfad1 = Path(__file__).parent / "room1.png"
    bild_bg_room1 = Image.open(bild_pfad1)
    bild_bg_room1 = bild_bg_room1.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room1 = ImageTk.PhotoImage(bild_bg_room1)

    bild_pfad2 = Path(__file__).parent / "room2.png"
    bild_bg_room2 = Image.open(bild_pfad2)
    bild_bg_room2 = bild_bg_room2.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room2 = ImageTk.PhotoImage(bild_bg_room2)

    bild_pfad3 = Path(__file__).parent / "room3.png"
    bild_bg_room3 = Image.open(bild_pfad3)
    bild_bg_room3 = bild_bg_room3.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room3 = ImageTk.PhotoImage(bild_bg_room3)

    bild_pfad4 = Path(__file__).parent / "room4.png"
    bild_bg_room4 = Image.open(bild_pfad4)
    bild_bg_room4 = bild_bg_room4.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room4 = ImageTk.PhotoImage(bild_bg_room4)

    bild_pfad5 = Path(__file__).parent / "room5.png"
    bild_bg_room5 = Image.open(bild_pfad5)
    bild_bg_room5 = bild_bg_room5.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room5 = ImageTk.PhotoImage(bild_bg_room5)

    bild_pfad6 = Path(__file__).parent / "room6.png"
    bild_bg_room6 = Image.open(bild_pfad6)
    bild_bg_room6 = bild_bg_room6.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room6 = ImageTk.PhotoImage(bild_bg_room6)

    bild_pfad7 = Path(__file__).parent / "room7.png"
    bild_bg_room7 = Image.open(bild_pfad7)
    bild_bg_room7 = bild_bg_room7.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room7 = ImageTk.PhotoImage(bild_bg_room7)

    bild_pfad8 = Path(__file__).parent / "room8.png"
    bild_bg_room8 = Image.open(bild_pfad8)
    bild_bg_room8 = bild_bg_room8.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room8 = ImageTk.PhotoImage(bild_bg_room8)

    bild_pfad9 = Path(__file__).parent / "room9.png"
    bild_bg_room9 = Image.open(bild_pfad9)
    bild_bg_room9 = bild_bg_room9.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room9 = ImageTk.PhotoImage(bild_bg_room9)

    bild_pfad10 = Path(__file__).parent / "room10.png"
    bild_bg_room10 = Image.open(bild_pfad10)
    bild_bg_room10 = bild_bg_room10.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room10 = ImageTk.PhotoImage(bild_bg_room10)

    bild_pfad11 = Path(__file__).parent / "room11.png"
    bild_bg_room11 = Image.open(bild_pfad11)
    bild_bg_room11 = bild_bg_room11.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_room11 = ImageTk.PhotoImage(bild_bg_room11)

    bild_pfad_on_floor_x = Path(__file__).parent / "on_floor_x.png"
    bild_bg_on_floor_x = Image.open(bild_pfad_on_floor_x)
    bild_bg_on_floor_x = bild_bg_on_floor_x.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
    bild_bg_on_floor_x = ImageTk.PhotoImage(bild_bg_on_floor_x)

    l_bg.config(image=bild_bg_room1)
    l_bg.image = bild_bg_room1
    b_go = Button(master=root, text="Remembered. Start.", bg="#cba42e", fg="black", font=("lowerresolution", 20))
    b_go.place(relx=0.5, rely=1, y=-100, anchor="s")
    rooms = {"1": room1, "2": room2, "3": room3, "4": room4, "5": room5, "6": room6, "7": room7, "8": room8, "9": room9, "10": room10, "11": room11}
    r = get_random()
    b_go.config(command=set_b_back)

def set_b_back():
    global b_back
    b_back = Button(master=root, text="Turn around (anomalies)", bg="#cba42e", fg="black", font=("lowerresolution", 20))
    b_back.place(relx=0.5, rely=1, y=-50, anchor="s")
    b_go.config(text="Go further (no anomalies)")
    set_counter_0()

def set_counter_0():
    global counter
    counter = 0
    l_bg.config(image=bild_bg_on_floor_x)
    l_bg.image = bild_bg_on_floor_x
    b_next_floor.place(relx=0.5, rely=0.5, y=250, anchor="center")
    b_go.place_forget()
    b_back.place_forget()
    l_counter.place(relx=0.5, rely=0.5, anchor="center")
    l_counter.config(text="--" + str(counter) + "--")
def counter_add():
    global counter
    counter += 1
    l_bg.config(image=bild_bg_on_floor_x)
    l_bg.image = bild_bg_on_floor_x
    b_next_floor.place(relx=0.5, rely=0.5, y=250, anchor="center")
    b_go.place_forget()
    b_back.place_forget()
    l_counter.place(relx=0.5, rely=0.5, anchor="center")
    l_counter.config(text="--" + str(counter) + "--")

def room1():
    l_bg.config(image=bild_bg_room1)
    l_bg.image = bild_bg_room1
    b_go.config(command=counter_add)
    b_back.config(command=set_counter_0)
def room2():
    l_bg.config(image=bild_bg_room2)
    l_bg.image = bild_bg_room2
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room3():
    l_bg.config(image=bild_bg_room3)
    l_bg.image = bild_bg_room3
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room4():
    l_bg.config(image=bild_bg_room4)
    l_bg.image = bild_bg_room4
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room5():
    l_bg.config(image=bild_bg_room5)
    l_bg.image = bild_bg_room5
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room6():
    l_bg.config(image=bild_bg_room6)
    l_bg.image = bild_bg_room6
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room7():
    l_bg.config(image=bild_bg_room7)
    l_bg.image = bild_bg_room7
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room8():
    l_bg.config(image=bild_bg_room8)
    l_bg.image = bild_bg_room8
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room9():
    l_bg.config(image=bild_bg_room9)
    l_bg.image = bild_bg_room9
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room10():
    l_bg.config(image=bild_bg_room10)
    l_bg.image = bild_bg_room10
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)
def room11():
    l_bg.config(image=bild_bg_room11)
    l_bg.image = bild_bg_room11
    b_go.config(command=set_counter_0)
    b_back.config(command=counter_add)

def get_random():
    ran = [("1", 40), ("2", 6), ("3", 6), ("4", 6), ("5", 6), ("6", 6), ("7", 6), ("8", 6), ("9", 6), ("10", 6), ("11", 6)]
    name = [room[0] for room in ran]
    chanches =[room[1] for room in ran]
    return random.choices(name, weights=chanches, k=1)[0]

def next_floor():
    r = get_random()
    rooms[r]()
    b_next_floor.place_forget()
    b_go.place(relx=0.5, rely=1, y=-100, anchor="s")
    b_back.place(relx=0.5, rely=1, y=-50, anchor="s")
    l_counter.place_forget()

root = Tk()
root.title("Corridor_Zer0_Ei8ht")
root.state("zoomed")
root.update_idletasks()

bild_pfad = Path(__file__).parent / "title.png"
bild_bg = Image.open(bild_pfad)
bild_bg = bild_bg.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
bild_bg = ImageTk.PhotoImage(bild_bg)
l_bg = Label(master=root, bg=root.cget("bg"), image=bild_bg)
l_bg.place(relx=0.5, rely=0.5, anchor="center")

b_close = Button(master=root, text="X", fg="black", bg="#ff5050", font=("bold", 20), command=root.destroy)
b_close.place(relx=1, rely=0, x=-20, y=20, width=50, height=50, anchor="ne")

b_start = Button(master=root, text="Start Game", fg="#780005", bg="#cba42e", activebackground="black", activeforeground="#780005",
                 font=("lowerresolution", 40), command=start_game)
b_start.place(relx=0.5, rely=0.5, anchor="center")

b_next_floor = Button(master=root, text="Next Floor", fg="#780005", bg="#cba42e", activebackground="black", activeforeground="#780005",
                 font=("lowerresolution", 40), command=next_floor)

l_counter = Label(master=root, text="--" + str(counter) + "--", bg="#DADB31", fg="black", font=("bold", 70))

root.mainloop()