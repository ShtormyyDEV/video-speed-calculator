from tkinter import *
# самая главная часть кода - математика. Здесь считается итоговое время
def calc_time(hours, minutes, sec, otime):
    minutes1 = hours*60
    minutes2 = sec/60
    # считаем это время в общей единице измерения(в минутах)
    minutes3 = minutes + minutes1 + minutes2
        # из заданного количества минут считаем на выбранной скорости новое время.
    alltime = minutes3 / otime
    allsec = round(alltime * 60)
    newmins = allsec // 60
    newhours = newmins // 60
    newmins = newmins % 60
    newsec = allsec % 60
    return f"Часов: {int(newhours)} Минут: {int(newmins)} Секунды: {round(newsec)}"
# создаём само окно для программы и делаем его настройки
window = Tk()
window.title("VideoSpeedCalculator")
window.geometry("400x500")
window.resizable(width = False, height = False)
frame = Frame(window, bg = "black")
frame.place(relx = 0.01, rely = 0.01, relheight = 0.98, relwidth = 0.98)

# делаем надписи, которые будут указывать на поля вывода и ввода

result_label = Label(frame, text = "тут будет вывод", bg = "grey", font = 100)
result_label.place(x = 0, y = 0, width = 400, height = 100)

hours_label = Label(frame, text = "<= часы", bg = "grey", font = 100)
hours_label.place(x = 280, y = 220, width = 100, height = 50)

min_label = Label(frame,text = " <= минуты", bg = "grey", font = 100)
min_label.place(x = 280, y = 320, width = 100, height = 50)

sec_label = Label(frame, text = "<= секунды", bg = "grey", font = 100)
sec_label.place(x = 280, y = 420, width = 100, height = 50)

# в 40 - 68 строках считается время, которое мы написали в ячейки для ввода и выбрали нужную кнопку со скоростью. Делается проверка на пустые поля.

def click_button1():
   try:
      h = int(hours1.get())
      m = int(min1.get())
      s = int(sec1.get()) 
      res = calc_time(h, m, s, 1.25)
      result_label.config(text = res)
   except ValueError:
    result_label.config(text= "Ошибка: Введите числа!")

def click_button2():
   try:
     h = int(hours1.get())
     m = int(min1.get())
     s = int(sec1.get()) 
     res = calc_time(h, m, s, 1.50)
     result_label.config(text = res)
   except ValueError:
    result_label.config(text= "Ошибка: Введите числа!")
    
def click_button3():
   try:
     h = int(hours1.get())
     m = int(min1.get())
     s = int(sec1.get()) 
     res = calc_time(h, m, s, 2)
     result_label.config(text = res)
   except ValueError:
    result_label.config(text= "Ошибка: Введите числа!")

# делаем кнопки

button1 = Button(frame, text = "1.25x", font = 50, bg = "grey", command = click_button1)
button1.place(x=20, y=120, width=100, height = 50)

button2 = Button(frame, text = "1.50x", font = 50, bg = "grey",  command = click_button2)
button2.place(x = 150, y = 120, width = 100, height = 50)

button3 = Button(frame, text = "2x", font = 50, bg = "grey",  command = click_button3)
button3.place(x = 280, y = 120, width = 100, height = 50)

# создаю пространство, куда надо нажимать для ввода чисел

hours1 = Entry(frame, font = 100, bg = "grey")
hours1.place(x = 20, y = 220, width = 200, height = 50)

min1 = Entry(frame, font = 100, bg = "grey")
min1.place(x=20, y = 320, width = 200, height = 50 )

sec1 = Entry(frame, font = 100, bg = "grey")
sec1.place(x=20, y = 420, width = 200, height = 50 )

window.mainloop()
