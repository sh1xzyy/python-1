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


# Запускаем главный цикл приложения
# Окно будет отображаться, пока пользователь его не закроет
root.mainloop()