import math
import tkinter as tk
from fractions import Fraction


class FX991ESPlus:
    def __init__(self, root):
        self.root = root
        root.title("Calculator FX-991ES Plus (mini)")
        self.mode_deg = True  # DEG by default
        self.ans = "0"

        self.display_var = tk.StringVar()
        self.display_var.set("")

        display = tk.Entry(root, textvariable=self.display_var, font=("Consolas", 18), bd=8, relief=tk.RIDGE, justify='right')
        display.grid(row=0, column=0, columnspan=6, sticky='we', padx=6, pady=6)

        self.mode_label = tk.Label(root, text='DEG', width=6)
        self.mode_label.grid(row=1, column=0)

        # Create buttons explicitly
        buttons = [
            ('7',1,1),('8',1,2),('9',1,3),('DEL',1,4),('AC',1,5),('ANS',1,6),
            ('4',2,1),('5',2,2),('6',2,3),('×',2,4),('÷',2,5),('^',2,6),
            ('1',3,1),('2',3,2),('3',3,3),('+',3,4),('-',3,5),('%',3,6),
            ('0',4,1),('.',4,2),('π',4,3),('e',4,4),('(',4,5),(')',4,6),
            ('sin',5,1),('cos',5,2),('tan',5,3),('ln',5,4),('log',5,5),('√',5,6),
            ('asin',6,1),('acos',6,2),('atan',6,3),('x!',6,4),('nPr',6,5),('nCr',6,6),
            ('Frac',7,1),('deg/rad',7,2),('Ans->',7,3),('=',7,4),
        ]

        for (txt,r,c) in buttons:
            b = tk.Button(root, text=txt, width=7, height=2, command=lambda t=txt: self.on_button(t))
            b.grid(row=r+0, column=c-1, padx=2, pady=2)

    def on_button(self, key):
        if key == 'AC':
            self.display_var.set("")
            return
        if key == 'DEL':
            s = self.display_var.get()
            self.display_var.set(s[:-1])
            return
        if key == 'deg/rad':
            self.mode_deg = not self.mode_deg
            self.mode_label.config(text='DEG' if self.mode_deg else 'RAD')
            return
        if key == 'ANS':
            self.display_var.set(self.display_var.get() + self.ans)
            return
        if key == 'Ans->':
            # copy display to ans
            self.ans = self.display_var.get() or self.ans
            return
        if key == '=':
            expr = self.display_var.get()
            try:
                val = self.safe_eval(expr)
                self.ans = str(val)
                self.display_var.set(self.format_result(val))
            except Exception:
                self.display_var.set('Error')
            return
        if key == 'Frac':
            try:
                val = float(self.display_var.get())
                fr = Fraction(val).limit_denominator()
                self.display_var.set(f"{fr.numerator}/{fr.denominator}")
            except Exception:
                self.display_var.set('Error')
            return

        # otherwise append
        s = self.display_var.get() + key
        self.display_var.set(s)

    def format_result(self, val):
        if isinstance(val, float) and val.is_integer():
            return str(int(val))
        return str(val)

    def safe_eval(self, expr):
        # Map calculator symbols to Python
        expr = expr.replace('×', '*').replace('÷', '/').replace('^', '**')
        expr = expr.replace('π', 'pi')
        expr = expr.replace('√', 'sqrt')

        # Allowed names
        ns = {
            'pi': math.pi,
            'e': math.e,
            'sqrt': math.sqrt,
            'ln': lambda x: math.log(x),
            'log': lambda x: math.log10(x),
            'fact': math.factorial,
            'abs': abs,
        }

        # trig wrappers that respect DEG/RAD
        def _wrap_trig(fn):
            def f(x):
                xv = float(x)
                if self.mode_deg:
                    xv = math.radians(xv)
                return fn(xv)
            return f

        def _wrap_itrig(fn):
            def f(x):
                res = fn(x)
                if self.mode_deg:
                    return math.degrees(res)
                return res
            return f

        ns.update({
            'sin': _wrap_trig(math.sin),
            'cos': _wrap_trig(math.cos),
            'tan': _wrap_trig(math.tan),
            'asin': _wrap_itrig(math.asin),
            'acos': _wrap_itrig(math.acos),
            'atan': _wrap_itrig(math.atan),
            'nPr': self._perm,
            'nCr': self._comb,
            'Ans': float(self.ans) if self.ans else 0.0,
        })

        # Evaluate using eval with restricted globals
        return eval(expr, {'__builtins__': None}, ns)

    def _perm(self, n, r=None):
        n = int(n)
        if r is None:
            return math.factorial(n)
        r = int(r)
        if r > n:
            raise ValueError('r>n')
        return math.factorial(n)//math.factorial(n-r)

    def _comb(self, n, r=None):
        n = int(n)
        if r is None:
            return math.factorial(n)
        r = int(r)
        if r > n:
            raise ValueError('r>n')
        return math.factorial(n)//(math.factorial(r)*math.factorial(n-r))


def main():
    root = tk.Tk()
    app = FX991ESPlus(root)
    root.mainloop()


if __name__ == '__main__':
    main()
