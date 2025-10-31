
import turtle
import random

def configure_screen():
    """
    Configura la pantalla principal del programa.

    - Crea una ventana con título, tamaño y color de fondo.
    - Devuelve el objeto 'screen' para poder manipularlo desde otras funciones.
    """
    screen = turtle.Screen()
    screen.title("This is the Bouncing Turtle")
    screen.setup(640, 480)
    screen.bgcolor("lightblue")

    return screen


def main():
    """
    Función principal del programa.

    - Crea una tortuga que se mueve dentro de la pantalla rebotando en los bordes.
    - Cada vez que rebota, su velocidad aumenta hasta un máximo predefinido.
    """

    # --- Configuración inicial de la pantalla y la tortuga ---
    screen = configure_screen()
    t = turtle.Turtle()
    t.shape("turtle")
    t.color("red")
    t.speed(0)   # velocidad de animación máxima
    t.penup()    # evita dibujar líneas hasta que inicie el movimiento

    # --- Determina los límites de movimiento según el tamaño de la ventana ---
    x_limit = screen.window_width() // 2 - 10
    y_limit = screen.window_height() // 2 - 10

    # --- Asigna una posición inicial aleatoria a la tortuga ---
    x = random.randint(-x_limit, x_limit)
    y = random.randint(-y_limit, y_limit)
    t.setpos(x, y)
    t.pendown()

    # --- Velocidades iniciales en los ejes X e Y ---
    x_speed = 2
    y_speed = 2

    # --- Límite máximo de velocidad en ambos ejes ---
    max_speed_x = 12
    max_speed_y = 12

    # --- Bucle principal del juego ---
    while True:
        # Evita que la tortuga se salga completamente del área visible
        if x > x_limit:
            t.setx(x_limit)
        if x < -x_limit:
            t.setx(-x_limit)
        if y > y_limit:
            t.sety(y_limit)
        if y < -y_limit:
            t.sety(-y_limit)

        # Actualiza la posición en función de la velocidad
        x += x_speed
        y += y_speed

        # --- Rebote en los bordes horizontales ---
        if not -x_limit < x < x_limit:
            # Aumenta la velocidad un 30% tras cada rebote
            x_speed = x_speed * 1.3
            # Limita la velocidad máxima para evitar comportamientos erráticos
            x_speed = max(-max_speed_x, min(max_speed_x, x_speed))
            # Invierte la dirección de movimiento
            x_speed = -x_speed

        # --- Rebote en los bordes verticales ---
        if not -y_limit < y < y_limit:
            y_speed = y_speed * 1.3
            y_speed = max(-max_speed_y, min(max_speed_y, y_speed))
            y_speed = -y_speed

        # --- Actualiza la dirección y mueve la tortuga ---
        t.setheading(t.towards(x, y))  # gira hacia el nuevo punto de destino
        t.goto(x, y)                    # mueve la tortuga a la nueva posición


# --- Punto de entrada del programa ---
if __name__ == "__main__":
    main()