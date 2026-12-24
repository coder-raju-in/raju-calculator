
import math
import ast
import operator
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#07111D")

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "log": math.log10,
    "ln": math.log,
}

def calculate_node(node):
    if isinstance(node, ast.Expression):
        return calculate_node(node.body)

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value

    if isinstance(node, ast.BinOp):
        op = type(node.op)
        if op in OPS:
            a = calculate_node(node.left)
            b = calculate_node(node.right)
            return OPS[op](a, b)

    if isinstance(node, ast.UnaryOp):
        op = type(node.op)
        if op in OPS:
            return OPS[op](calculate_node(node.operand))

    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name):
            name = node.func.id
            if name in FUNCTIONS and len(node.args) == 1:
                return FUNCTIONS[name](calculate_node(node.args[0]))

    raise ValueError("Invalid Expression")


class Calculator(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical",
                         padding=12, spacing=12, **kwargs)

        self.expression = ""
        self.history = []

        self.display = Label(
            text="0",
            font_size="38sp",
            color=get_color_from_hex("#FFFFFF"),
            halign="right",
            valign="middle",
            size_hint_y=0.22
        )
        self.display.bind(size=self.display.setter("text_size"))
        self.add_widget(self.display)

        self.subdisplay = Label(
            text="RAJU CALCULATOR",
            font_size="14sp",
            color=get_color_from_hex("#00CFFF"),
            size_hint_y=0.08
        )
        self.add_widget(self.subdisplay)

        keys = [
            ["AC", "DEL", "(", ")"],
            ["sin(", "cos(", "tan(", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["√", "x²", "%", "="],
            ["0", ".", "log(", "ln("]
        ]

        grid = GridLayout(cols=4, spacing=8)

        for line in keys:
            for key in line:
                btn = Button(
                    text=key,
                    font_size="20sp",
                    bold=True,
                    background_normal="",
                    background_color=self.button_color(key),
                    color=(1, 1, 1, 1)
                )
                btn.bind(on_press=self.press)
                grid.add_widget(btn)

        self.add_widget(grid)

    def button_color(self, key):
        if key == "=":
            return get_color_from_hex("#00AEEF")
        if key in ["AC", "DEL"]:
            return get_color_from_hex("#A83245")
        if key in ["+", "-", "×", "÷", "%"]:
            return get_color_from_hex("#174A70")
        if key in ["sin(", "cos(", "tan(", "√",
                   "x²", "log(", "ln("]:
            return get_color_from_hex("#174E58")
        return get_color_from_hex("#15283D")

    def press(self, instance):
        key = instance.text

        if key == "AC":
            self.expression = ""

        elif key == "DEL":
            self.expression = self.expression[:-1]

        elif key == "=":
            self.solve()
            return

        elif key == "√":
            self.expression += "sqrt("

        elif key == "x²":
            self.expression += "**2"

        elif key == "%":
            self.expression += "/100"

        elif key == "×":
            self.expression += "*"

        elif key == "÷":
            self.expression += "/"

        else:
            self.expression += key

        self.display.text = self.expression or "0"

    def solve(self):
        try:
            tree = ast.parse(self.expression, mode="eval")
            result = calculate_node(tree)

            if isinstance(result, complex):
                raise ValueError("Invalid result")

            if not math.isfinite(float(result)):
                raise ValueError("Invalid result")

            answer = round(result, 10)
            self.history.append(
                self.expression + " = " + str(answer)
            )
            self.subdisplay.text = "Calculation Complete"
            self.expression = str(answer)
            self.display.text = self.expression

        except Exception:
            self.subdisplay.text = "Invalid Calculation"
            self.display.text = "Error"
            self.expression = ""


class RajuCalculatorApp(App):

    def build(self):
        self.title = "RAJU CALCULATOR"
        return Calculator()


if __name__ == "__main__":
    RajuCalculatorApp().run()
