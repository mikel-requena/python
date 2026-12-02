import ttkbootstrap as tb

def mostrar(evento):
    pantalla.config(text=entrada.get())

ventana = tb.Window()
ventana.config(bg="orange")

entrada = tb.Entry(ventana, width=25)
entrada.pack(pady=5)
entrada.focus()
entrada.bind("<Return>", mostrar)

pantalla = tb.Label(ventana, text="0", bootstyle="inverse-info")
pantalla.pack(padx=20, pady=10, fill="x")

botones = tb.Frame(ventana, bootstyle="warning")
botones.pack(pady=10)

uno = tb.Button(botones, text="1", width=10)
uno.grid(row=2, column=0, padx=5, pady=5)
dos = tb.Button(botones, text="2", width=10)
dos.grid(row=2, column=1, padx=5, pady=5)
tres = tb.Button(botones, text="3", width=10)
tres.grid(row=2, column=2, padx=5, pady=5)
cuatro = tb.Button(botones, text="4", width=10)
cuatro.grid(row=1, column=0, padx=5, pady=5)
cinco = tb.Button(botones, text="5", width=10)
cinco.grid(row=1, column=1, padx=5, pady=5)
seis = tb.Button(botones, text="6", width=10)
seis.grid(row=1, column=2, padx=5, pady=5)
siete = tb.Button(botones, text="7", width=10)
siete.grid(row=0, column=0, padx=5, pady=5)
ocho = tb.Button(botones, text="8", width=10)
ocho.grid(row=0, column=1, padx=5, pady=5)
nueve = tb.Button(botones, text="9", width=10)
nueve.grid(row=0, column=2, padx=5, pady=5)
cero = tb.Button(botones, text="0", width=10)
cero.grid(row=3, column=0, padx=5, pady=5)

dividir = tb.Button(botones, text="/", width=10)
dividir.grid(row=0, column=3, padx=5, pady=5)
multiplicar = tb.Button(botones, text="*", width=10)
multiplicar.grid(row=1, column=3, padx=5, pady=5)
restar = tb.Button(botones, text="-", width=10)
restar.grid(row=2, column=3, padx=5, pady=5)
sumar = tb.Button(botones, text="+", width=10)
sumar.grid(row=3, column=3, padx=5, pady=5)
igual = tb.Button(botones, text="=", width=10)
igual.grid(row=3, column=2, padx=5, pady=5)
punto = tb.Button(botones, text=".", width=10)
punto.grid(row=3, column=1, padx=5, pady=5)

ventana.mainloop()