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

# Запускаем главный цикл приложения
# Окно будет отображаться, пока пользователь его не закроет
root.mainloop()