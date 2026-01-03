from tkinter import *

# Создаем главное окно приложения (экземпляр tkinter)
root = Tk()

# Заголовок
root.title('python-1')

# Размер экрана а также запрет на увеличение/уменьшение окна
root.geometry('400x400')
root.resizable(width=False, height=False)


# Задний фон 2 способа
# root.config(bg='grey')
root['bg'] = 'grey'


def click():
	print('Привет')


# Кнопка
btn = Button(root,
 			text='Кнопка',
 			command=click,
 			font=('Comic Sans MS', 20, 'bold'),
 			bg='lime',
 			activebackground='red',
 			activeforeground='white',
 			fg='brown'
 )
btn.pack()


# Label
label = Label(root,
 			text='Текст',
 			font=('Comic Sans MS', 20, 'bold'),
 			bg='lime',
 			fg='brown'
 )
label.pack()

# Img
# img = PhotoImage(file='url картинки')
# l_logo = Label(root, image=img)
# l_logo.pack()


e = Entry(root, show="*")
e.insert(0, 'Hello')
# e.insert(5, ' World')
e.insert(END, ' World')
e.pack()



def add():
	e.insert(END, 'Hello')


def delete():
	e.delete(0, END)

def get():
	label1['text'] = e.get()

btn1 = Button(root, font='Arial 15', text='insert', command=add)
btn1.pack(side=LEFT)

btn2 = Button(root, font='Arial 15', text='delete', command=delete)
btn2.pack(expand=1)

btn3 = Button(root, font='Arial 15', text='get', command=get)
btn3.pack(side=RIGHT)



label1 = Label(root, bg='black', fg='white')
label1.pack(expand=1, fill=X)
# label1.pack(expand=1, anchor=SW)

label2 = Label(root, bg='black', fg='white', text='Привет', padx=20, pady=20)
label2.place(x=10, y=10)
label2.place(relx=0.5, rely=0.5, anchor=CENTER, relwidth=0.5, relheight=0.5)


# Запускаем главный цикл приложения
# Окно будет отображаться, пока пользователь его не закроет
root.mainloop()