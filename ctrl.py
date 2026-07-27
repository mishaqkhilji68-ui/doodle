from tkinter import *
root=Tk()
root.title("length converter app")
root.geometry('400x400')
lb1=Label(text="hey!kid",fg="black",bg="blue",height=1,width=10)
num1=Label(text="enter first number",bg="white")
inch_entry=Entry()
def d():
    inches=float(inch_entry.get())
    centimeters=inches*2.54
    box.insert(END,"multiplied length:")
    result=str(inches)+"inches="+str(centimeters)+"centimeters"
    box.insert(END,result)
box=Text(root,height=4,width=45,bg="white",fg="black")
button=Button(root,text="convert",fg="black",bg="red",command=d,height=1)
lb1.pack()
num1.pack()
inch_entry.pack()
box.pack()
button.pack()
root.mainloop()