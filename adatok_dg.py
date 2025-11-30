class ShapeDataDG:
    def __init__(self, shape_type, x, y, size, color):
        self.shape_type = shape_type
        self.x = x
        self.y = y
        self.size = size
        self.color = color

    def to_text_dg(self):
        return f"{self.shape_type};{self.x};{self.y};{self.size};{self.color}"
def shape_list_to_text_dg(shapes):
    lines = []
    for s in shapes:
        lines.append(s.to_text_dg())
    return "\n".join(lines)

