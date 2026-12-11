import tkinter as tk
from tkinter import ttk

from structures import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)

COLORS = {
    "bg": "#111111",
    "panel": "#1b1b1b",
    "fg": "#eeeeee",
    "muted": "#8a8a8a",
    "accent": "#e63946",
    "node": "#262626",
    "border": "#eeeeee",
    "found": "#f4a261",
    "ok": "#8bd17c",
    "error": "#ff6b6b",
}

FONT = ("Consolas", 11)
FONT_BOLD = ("Consolas", 11, "bold")

LIST_ACTIONS = [
    ("Dodaj na początku", "add_at_beginning", True),
    ("Dodaj na końcu", "add_at_end", True),
    ("Usuń z początku", "remove_from_beginning", False),
    ("Usuń z końca", "remove_from_end", False),
    ("Usuń wartość", "remove_value", True),
    ("Szukaj", "find", True),
]
QUEUE_ACTIONS = [
    ("enqueue", "enqueue", True),
    ("dequeue", "dequeue", False),
    ("peek", "peek", False),
]
STACK_ACTIONS = [
    ("push", "push", True),
    ("pop", "pop", False),
]

STRUCTURES = {
    "Lista jednokierunkowa": {
        "cls": SinglyLinkedList, "actions": LIST_ACTIONS,
        "doubly": False, "circular": False, "labels": ("head", "tail"),
    },
    "Lista dwukierunkowa": {
        "cls": DoublyLinkedList, "actions": LIST_ACTIONS,
        "doubly": True, "circular": False, "labels": ("head", "tail"),
    },
    "Lista cykliczna jednokierunkowa": {
        "cls": CircularSinglyLinkedList, "actions": LIST_ACTIONS,
        "doubly": False, "circular": True, "labels": ("head", "tail"),
    },
    "Lista cykliczna dwukierunkowa": {
        "cls": CircularDoublyLinkedList, "actions": LIST_ACTIONS,
        "doubly": True, "circular": True, "labels": ("head", "tail"),
    },
    "Kolejka FIFO": {
        "cls": QueueFIFO, "actions": QUEUE_ACTIONS,
        "doubly": False, "circular": False, "labels": ("front", "rear"),
    },
    "Stos LIFO": {
        "cls": StackLIFO, "actions": STACK_ACTIONS,
        "doubly": False, "circular": False, "labels": ("top", "bottom"),
    },
}

ADD_METHODS = ("add_at_beginning", "add_at_end", "enqueue", "push")

NODE_W = 64
NODE_H = 44
GAP = 56
X0 = 90
Y0 = 90


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Listy wiązane, kolejka FIFO i stos LIFO")
        self.root.geometry("1000x560")
        self.root.configure(bg=COLORS["bg"])

        self.instances = {name: cfg["cls"]() for name, cfg in STRUCTURES.items()}
        self.highlight = None

        self._setup_style()
        self._build_top()
        self._build_buttons_frame()
        self._build_canvas()
        self._build_info()

        self.combo.current(0)
        self.on_structure_change()

    def _setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "TCombobox",
            fieldbackground=COLORS["panel"],
            background=COLORS["panel"],
            foreground=COLORS["fg"],
            arrowcolor=COLORS["fg"],
            bordercolor=COLORS["border"],
        )
        style.map("TCombobox", fieldbackground=[("readonly", COLORS["panel"])])
        self.root.option_add("*TCombobox*Listbox.background", COLORS["panel"])
        self.root.option_add("*TCombobox*Listbox.foreground", COLORS["fg"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", COLORS["accent"])

    def _build_top(self):
        top = tk.Frame(self.root, bg=COLORS["bg"])
        top.pack(fill="x", padx=16, pady=(16, 8))

        tk.Label(top, text="Struktura:", bg=COLORS["bg"], fg=COLORS["fg"], font=FONT_BOLD).pack(side="left")
        self.combo = ttk.Combobox(
            top, values=list(STRUCTURES.keys()), state="readonly", width=34, font=FONT
        )
        self.combo.pack(side="left", padx=(8, 24))
        self.combo.bind("<<ComboboxSelected>>", lambda event: self.on_structure_change())

        tk.Label(top, text="Liczba:", bg=COLORS["bg"], fg=COLORS["fg"], font=FONT_BOLD).pack(side="left")
        self.entry = tk.Entry(
            top, width=12, font=FONT, bg=COLORS["panel"], fg=COLORS["fg"],
            insertbackground=COLORS["fg"], relief="flat",
            highlightthickness=1, highlightbackground=COLORS["muted"],
            highlightcolor=COLORS["accent"],
        )
        self.entry.pack(side="left", padx=8, ipady=4)

    def _build_buttons_frame(self):
        self.buttons_frame = tk.Frame(self.root, bg=COLORS["bg"])
        self.buttons_frame.pack(fill="x", padx=16, pady=8)

    def _build_canvas(self):
        wrapper = tk.Frame(self.root, bg=COLORS["bg"])
        wrapper.pack(fill="both", expand=True, padx=16, pady=8)

        self.canvas = tk.Canvas(
            wrapper, height=260, bg=COLORS["panel"], highlightthickness=1,
            highlightbackground=COLORS["muted"],
        )
        scrollbar = tk.Scrollbar(wrapper, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=scrollbar.set)
        self.canvas.pack(fill="both", expand=True)
        scrollbar.pack(fill="x")

    def _build_info(self):
        info = tk.Frame(self.root, bg=COLORS["bg"])
        info.pack(fill="x", padx=16, pady=(4, 16))

        self.info_label = tk.Label(
            info, text="", bg=COLORS["bg"], fg=COLORS["fg"], font=FONT,
            anchor="w", justify="left",
        )
        self.info_label.pack(fill="x")

        self.message_label = tk.Label(
            info, text="", bg=COLORS["bg"], fg=COLORS["muted"], font=FONT_BOLD,
            anchor="w", justify="left",
        )
        self.message_label.pack(fill="x", pady=(6, 0))

    def current_name(self):
        return self.combo.get()

    def current_config(self):
        return STRUCTURES[self.current_name()]

    def current_structure(self):
        return self.instances[self.current_name()]

    def on_structure_change(self):
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        for label, method_name, needs_input in self.current_config()["actions"]:
            button = tk.Button(
                self.buttons_frame, text=label, font=FONT,
                bg=COLORS["panel"], fg=COLORS["fg"],
                activebackground=COLORS["accent"], activeforeground=COLORS["fg"],
                relief="flat", bd=0, padx=12, pady=6, cursor="hand2",
                command=lambda l=label, m=method_name, n=needs_input: self.run_action(l, m, n),
            )
            button.pack(side="left", padx=(0, 8))

        self.highlight = None
        self.set_message(f"Wybrano: {self.current_name()}", "muted")
        self.refresh()

    def read_value(self):
        text = self.entry.get().strip()
        try:
            return int(text)
        except ValueError:
            self.set_message("Niepoprawny wpis: wpisz liczbę całkowitą.", "error")
            return None

    def run_action(self, label, method_name, needs_input):
        structure = self.current_structure()
        args = ()
        if needs_input:
            value = self.read_value()
            if value is None:
                return
            args = (value,)

        self.highlight = None
        count_before = structure.count_elements()
        result = getattr(structure, method_name)(*args)
        self.report(label, method_name, args, result, count_before)
        self.refresh()

    def report(self, label, method_name, args, result, count_before):
        structure = self.current_structure()

        if method_name in ADD_METHODS:
            self.set_message(f"{label}: dodano {args[0]}.", "ok")
        elif method_name == "find":
            if count_before == 0:
                self.set_message("Struktura jest pusta.", "error")
            elif result is None:
                self.set_message(f"Nie znaleziono wartości {args[0]}.", "error")
            else:
                self.highlight = structure.to_list().index(args[0])
                self.set_message(
                    f"Znaleziono {args[0]} na pozycji {self.highlight + 1} (pierwsze wystąpienie).", "ok"
                )
        elif count_before == 0:
            self.set_message(f"{label}: struktura jest pusta, wynik: None.", "error")
        elif result is None:
            self.set_message(f"Nie znaleziono wartości {args[0]}.", "error")
        elif method_name == "peek":
            self.set_message(f"peek: pierwszy element to {result} (bez usuwania).", "ok")
        else:
            self.set_message(f"{label}: wynik {result}.", "ok")

    def set_message(self, text, kind):
        color = COLORS.get(kind, COLORS["fg"])
        self.message_label.config(text=text, fg=color)

    def refresh(self):
        structure = self.current_structure()
        values = structure.to_list()
        first_label, last_label = self.current_config()["labels"]

        start = values[0] if values else "—"
        end = values[-1] if values else "—"
        self.info_label.config(
            text=(
                f"{first_label}: {start}   |   {last_label}: {end}   |   "
                f"liczba elementów: {structure.count_elements()}\n"
                f"wartości: {values}"
            )
        )
        self.draw(values)

    def draw(self, values):
        canvas = self.canvas
        canvas.delete("all")
        cfg = self.current_config()
        n = len(values)

        if n == 0:
            canvas.create_text(
                X0, Y0 + NODE_H / 2, text="(struktura jest pusta)", anchor="w",
                fill=COLORS["muted"], font=FONT,
            )
            canvas.configure(scrollregion=(0, 0, 600, 260))
            return

        first_label, last_label = cfg["labels"]
        mid = Y0 + NODE_H / 2

        for i, value in enumerate(values):
            x = X0 + i * (NODE_W + GAP)
            fill = COLORS["found"] if i == self.highlight else COLORS["node"]
            text_color = COLORS["bg"] if i == self.highlight else COLORS["fg"]

            canvas.create_rectangle(
                x, Y0, x + NODE_W, Y0 + NODE_H, fill=fill, outline=COLORS["border"], width=2
            )
            canvas.create_text(
                x + NODE_W / 2, mid, text=str(value), fill=text_color, font=FONT_BOLD
            )

            tag = None
            if n == 1:
                tag = f"{first_label} / {last_label}"
            elif i == 0:
                tag = first_label
            elif i == n - 1:
                tag = last_label
            if tag:
                canvas.create_text(
                    x + NODE_W / 2, Y0 - 22, text=tag, fill=COLORS["accent"], font=FONT_BOLD
                )

            if i < n - 1:
                self._arrows_between(x + NODE_W, x + NODE_W + GAP, mid, cfg["doubly"])

        last_x = X0 + (n - 1) * (NODE_W + GAP)

        if cfg["circular"]:
            self._draw_cycle(n, last_x, cfg["doubly"])
        else:
            canvas.create_line(
                last_x + NODE_W, mid, last_x + NODE_W + 28, mid,
                arrow=tk.LAST, fill=COLORS["fg"], width=2,
            )
            canvas.create_text(
                last_x + NODE_W + 34, mid, text="None", anchor="w",
                fill=COLORS["muted"], font=FONT,
            )
            if cfg["doubly"]:
                canvas.create_line(
                    X0, mid, X0 - 28, mid, arrow=tk.LAST, fill=COLORS["fg"], width=2
                )
                canvas.create_text(
                    X0 - 34, mid, text="None", anchor="e", fill=COLORS["muted"], font=FONT
                )

        canvas.configure(scrollregion=(0, 0, last_x + NODE_W + 120, 260))

    def _arrows_between(self, x1, x2, mid, doubly):
        canvas = self.canvas
        if doubly:
            canvas.create_line(
                x1, mid - 8, x2, mid - 8, arrow=tk.LAST, fill=COLORS["fg"], width=2
            )
            canvas.create_line(
                x2, mid + 8, x1, mid + 8, arrow=tk.LAST, fill=COLORS["fg"], width=2
            )
        else:
            canvas.create_line(x1, mid, x2, mid, arrow=tk.LAST, fill=COLORS["fg"], width=2)

    def _draw_cycle(self, n, last_x, doubly):
        canvas = self.canvas
        bottom = Y0 + NODE_H
        first_cx = X0 + NODE_W / 2
        last_cx = last_x + NODE_W / 2

        if n == 1:
            points = [
                first_cx + 10, bottom,
                first_cx + 10, bottom + 36,
                first_cx - 10, bottom + 36,
                first_cx - 10, bottom,
            ]
            canvas.create_line(
                *points, arrow=tk.BOTH if doubly else tk.LAST,
                fill=COLORS["accent"], width=2,
            )
            canvas.create_text(
                first_cx, bottom + 54, text="wskazuje na siebie",
                fill=COLORS["muted"], font=FONT,
            )
            return

        forward = [
            last_cx + 10, bottom,
            last_cx + 10, bottom + 36,
            first_cx + 10, bottom + 36,
            first_cx + 10, bottom,
        ]
        canvas.create_line(*forward, arrow=tk.LAST, fill=COLORS["accent"], width=2)
        canvas.create_text(
            (first_cx + last_cx) / 2, bottom + 50, text="tail → head",
            fill=COLORS["muted"], font=FONT,
        )

        if doubly:
            backward = [
                first_cx - 10, bottom,
                first_cx - 10, bottom + 64,
                last_cx - 10, bottom + 64,
                last_cx - 10, bottom,
            ]
            canvas.create_line(*backward, arrow=tk.LAST, fill=COLORS["accent"], width=2)
            canvas.create_text(
                (first_cx + last_cx) / 2, bottom + 78, text="head → tail (wstecz)",
                fill=COLORS["muted"], font=FONT,
            )


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()
