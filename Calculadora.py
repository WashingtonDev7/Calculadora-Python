import tkinter as tk

def somar():
    resultado["text"] = int(numero1.get()) + int(numero2.get())

janela = tk.Tk()
janela.title("Minha Calculadora")
janela.geometry("300x200")

tk.Label(janela, text="Número 1").pack()
numero1 = tk.Entry(janela)
numero1.pack()

tk.Label(janela, text="Número 2").pack()
numero2 = tk.Entry(janela)
numero2.pack()

botao = tk.Button(janela, text="Somar", command=somar)
botao.pack()

resultado = tk.Label(janela, text="Resultado")
resultado.pack()

janela.mainloop()
