from tkinter import *

window = Tk()
window.title('event handler')
window.geometry('100x100')

def handle_keypress(event):
    print(event.char())

window.bind("<Key>",handle_keypress)

def handle_click():
    print('hi')
widget = Button(text='press me',width=2,height=1)
widget.pack()



widget.bind("<Button-1>",handle_click)




window.mainloop()