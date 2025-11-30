import turtle
import time
from rajzmodul_dg import draw_circle_dg, draw_square_dg, draw_triangle_dg
from adatok_dg import ShapeDataDG, shape_list_to_text_dg


class ShapeAppDG:
    def __init__(self, root):
        self.root = root
        self.current_shape = "kör"
        self.current_color = "red"
        self.size = 40
        self.shapes = []
        self.start_time = time.time()
        root.title("FormaRajzoló DG")
        root.setup(width=800, height=600)
        self.info = turtle.Turtle()
        self.info.hideturtle()
        self.info.penup()
        self.draw_info_dg()
        root.onclick(self.handle_click_dg)
        root.listen()
        root.onkey(self.set_circle_dg, "1")
        root.onkey(self.set_square_dg, "2")
        root.onkey(self.set_triangle_dg, "3")
        root.onkey(self.set_color_red_dg, "r")
        root.onkey(self.set_color_green_dg, "g")
        root.onkey(self.set_color_blue_dg, "b")
        root.onkey(self.print_shapes_dg, "p")

    def draw_info_dg(self):
        self.info.clear()
        self.info.goto(-380, 260)
        self.info.write("1: kör  2: négyzet  3: háromszög   r/g/b: szín   p: listázás", font=("Arial", 12, "normal"))
        self.info.goto(-380, 235)
        elapsed = int(time.time() - self.start_time)
        text = f"Aktuális forma: {self.current_shape}   Szín: {self.current_color}   Idő: {elapsed} mp"
        self.info.write(text, font=("Arial", 12, "normal"))

    def handle_click_dg(self, x, y):
        shape = self.current_shape
        color = self.current_color
        size = self.size
        if shape == "kör":
            draw_circle_dg(x, y, size, color)
        elif shape == "négyzet":
            draw_square_dg(x, y, size, color)
        elif shape == "háromszög":
            draw_triangle_dg(x, y, size, color)
        data = ShapeDataDG(shape, int(x), int(y), size, color)
        self.shapes.append(data)
        self.draw_info_dg()

    def set_circle_dg(self):
        self.current_shape = "kör"
        self.draw_info_dg()

    def set_square_dg(self):
        self.current_shape = "négyzet"
        self.draw_info_dg()

    def set_triangle_dg(self):
        self.current_shape = "háromszög"
        self.draw_info_dg()

    def set_color_red_dg(self):
        self.current_color = "red"
        self.draw_info_dg()

    def set_color_green_dg(self):
        self.current_color = "green"
        self.draw_info_dg()

    def set_color_blue_dg(self):
        self.current_color = "blue"
        self.draw_info_dg()

    def print_shapes_dg(self):
        print("Rajzolt alakzatok:")
        text = shape_list_to_text_dg(self.shapes)
        if text:
            print(text)
        else:
            print("Nincs egy alakzat sem.")


def main():
    root = turtle.Screen()
    app = ShapeAppDG(root)
    turtle.done()

if __name__ == "__main__":
    main()
