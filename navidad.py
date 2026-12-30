import math
import random
import tkinter as tk

ANCHO, ALTO = 800, 600
COLORES = ["#ff3b3b", "#ffd93b", "#3bc9ff", "#ff7ae0", "#ffffff"]

ventana = tk.Tk()
ventana.title("Feliz Navidad")
ventana.resizable(False, False)
lienzo = tk.Canvas(ventana, width=ANCHO, height=ALTO,
                   bg="#0b1630", highlightthickness=0)
lienzo.pack()

# Suelo nevado y tronco
lienzo.create_oval(-200, 510, ANCHO + 200, 760, fill="#eef4ff", outline="")
lienzo.create_rectangle(375, 470, 425, 535, fill="#6b3f1d", outline="")

# Árbol: (altura de la punta, altura de la base, medio ancho)
for punta, base, mitad in [(270, 480, 170), (210, 390, 135), (150, 300, 100)]:
    lienzo.create_polygon(400, punta, 400 - mitad, base, 400 + mitad, base,
                          fill="#14693a", outline="#1f8a4c", width=3)

# Luces del árbol
luces = []
for y, mitad in [(245, 40), (285, 75), (345, 65), (380, 105),
                 (430, 95), (465, 140)]:
    for x in range(400 - mitad, 401 + mitad, 35):
        dy = random.randint(-7, 7)
        luces.append(lienzo.create_oval(x - 6, y + dy - 6, x + 6, y + dy + 6,
                                        fill=random.choice(COLORES), outline=""))

# Estrella
puntos = []
for i in range(10):
    radio = 34 if i % 2 == 0 else 14
    angulo = math.radians(i * 36 - 90)
    puntos += [400 + radio * math.cos(angulo), 145 + radio * math.sin(angulo)]
estrella = lienzo.create_polygon(puntos, fill="#ffd93b", outline="")

# Regalos
for x, y, lado, color in [(240, 480, 60, "#d62839"), (305, 505, 45, "#2a6fdb"),
                          (500, 490, 55, "#8e44ad")]:
    centro = x + lado / 2
    lienzo.create_rectangle(x, y, x + lado, y + lado, fill=color, outline="")
    lienzo.create_rectangle(centro - 5, y, centro + 5, y + lado,
                            fill="#ffd93b", outline="")
    lienzo.create_oval(centro - 18, y - 12, centro, y, outline="#ffd93b", width=4)
    lienzo.create_oval(centro, y - 12, centro + 18, y, outline="#ffd93b", width=4)

# Mensaje
mensaje = lienzo.create_text(400, 60, text="¡Feliz Navidad!",
                             font=("Georgia", 48, "bold"), fill="white")

# Nieve: [figura, velocidad, fase]
copos = []
for _ in range(180):
    x, y, r = random.randint(0, ANCHO), random.randint(0, ALTO), random.randint(1, 4)
    copo = lienzo.create_oval(x - r, y - r, x + r, y + r, fill="white", outline="")
    copos.append([copo, r * 0.6 + 0.5, random.uniform(0, 6.28)])

cuadro = 0


def animar():
    global cuadro
    cuadro += 1

    for copo in copos:
        figura, velocidad, fase = copo
        lienzo.move(figura, math.sin(cuadro / 20 + fase) * 0.8, velocidad)
        x1, y1, x2, _ = lienzo.coords(figura)
        if y1 > ALTO:  # vuelve a aparecer arriba
            r = (x2 - x1) / 2
            x = random.randint(0, ANCHO)
            lienzo.coords(figura, x - r, -2 * r, x + r, 0)

    if cuadro % 12 == 0:
        for luz in luces:
            lienzo.itemconfig(luz, fill=random.choice(COLORES))
        lienzo.itemconfig(mensaje, fill=random.choice(COLORES))

    brillo = "#ffd93b" if (cuadro // 15) % 2 == 0 else "#fff6b0"
    lienzo.itemconfig(estrella, fill=brillo)

    ventana.after(30, animar)


animar()
ventana.mainloop()
