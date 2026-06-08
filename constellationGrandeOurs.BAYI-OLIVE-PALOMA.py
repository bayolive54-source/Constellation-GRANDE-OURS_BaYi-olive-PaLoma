import turtle
import random

# 1. Configuration de la scène
screen = turtle.Screen()
screen.setup(width=900, height=700)
screen.bgcolor("#090B10")  # Bleu nuit très profond
screen.title("Grande Ourse - Mode Épuré")
screen.tracer(0)  # Rendu instantané et propre

# 2. Coordonnées de la Grande Ourse
stars_coords = {
    "Alkaid":    (-280, 150, 7),
    "Mizar":     (-190, 115, 7),
    "Alioth":    (-110, 75, 8),
    "Megrez":    (-30, 55, 6),
    "Phecda":    (-50, -45, 7),
    "Merak":     (90, -65, 8),
    "Dubhe":     (110, 65, 9)
}

connections = [
    ("Alkaid", "Mizar"), ("Mizar", "Alioth"), ("Alioth", "Megrez"),
    ("Megrez", "Phecda"), ("Phecda", "Merak"), ("Merak", "Dubhe"),
    ("Dubhe", "Megrez")
]

# 3. Création des stylos
back_pen = turtle.Turtle()
back_pen.hideturtle()

line_pen = turtle.Turtle()
line_pen.hideturtle()

star_pen = turtle.Turtle()
star_pen.hideturtle()

# --- Dessin du fond étoilé aléatoire ---
back_pen.penup()
for _ in range(120):
    x = random.randint(-450, 450)
    y = random.randint(-350, 350)
    back_pen.goto(x, y)
    size = random.choice([1, 1.5, 2])
    color = random.choice(["#2C3545", "#424F66", "#5C6E8D"])
    back_pen.dot(size, color)

# --- Dessin des lignes de connexion de la constellation ---
line_pen.pensize(1)
line_pen.color("#3A4454")  # Lignes discrètes
for start, end in connections:
    x1, y1, _ = stars_coords[start]
    x2, y2, _ = stars_coords[end]
    line_pen.penup()
    line_pen.goto(x1, y1)
    line_pen.pendown()
    line_pen.goto(x2, y2)

# --- Dessin des étoiles principales (Points d'éclat) ---
for name, (x, y, size) in stars_coords.items():
    star_pen.penup()
    star_pen.goto(x, y)
    # Effet de halo superposé sans aucune écriture
    star_pen.dot(size * 2.8, "#B59410")  # Halo doré doux
    star_pen.dot(size * 1.8, "#E6C655")  # Centre or vif
    star_pen.dot(size * 0.9, "#FFFFFF")  # Cœur blanc pur
    star_pen.penup()
    star_pen.goto(-220, 240)
    star_pen.color("#E6C655")
    star_pen.write("ConSteLlaTion De lA GRANDE-OURS", font=("Baskerville", 22, "bold"))
   
screen.update()
screen.mainloop()