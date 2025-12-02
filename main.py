import tkinter as tk
from tkinter import ttk, messagebox
from math import convert

CATEGORIES = {
    "длина": ["мм", "см", "дм", "м", "км"],
    "масса": ["мг", "г", "кг", "т"],
    "время": ["мс", "с", "мин", "ч", "сут"],
    "сила тока": ["мА", "А", "кА"],
    "температура": ["°C", "K"]
}

class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Конвертер единиц физических величин")
        self.root.geometry("550x430")
        self.root.resizable(True, True)

        #Меню
        main_menu = tk.Menu(root)
        root.option_add("*tearOff", False)

        file_menu = tk.Menu(main_menu)
        file_menu.add_command(label="Exit", command=root.quit)
        main_menu.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(main_menu)
        help_menu.add_command(label="About", command=self.show_about)
        main_menu.add_cascade(label="Help", menu=help_menu)

        root.config(menu=main_menu)

        #Заголовок
        title_label = tk.Label(root, text="Конвертер единиц физических величин",
                               font=("Helvetica", 16, "bold"), fg="purple")
        title_label.pack(pady=(30, 5))

        #Вкладки
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill="both", padx=15, pady=10)
        self.entry_from = {}
        self.entry_to = {}
        self.listbox_from = {}
        self.listbox_to = {}
        self.result_label = {}

        for category, units in CATEGORIES.items():
            self.create_tab(category, units)

    def create_tab(self, category, units):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text=category.capitalize())
        content_frame = tk.Frame(frame, bg="#f0f0f0")
        content_frame.pack(expand=True, fill="both", padx=20, pady=15)

        #Левая часть окна
        left_frame = tk.Frame(content_frame, bg="#f0f0f0")
        left_frame.grid(row=0, column=0, padx=10, pady=5, sticky="n")
        tk.Label(left_frame, text="Исходная величина", font=("Helvetica", 14, "bold"), bg="#f0f0f0").pack()
        entry_from = tk.Entry(left_frame, width=15, font=("Helvetica", 14), justify="center")
        entry_from.pack(pady=5)
        self.entry_from[category] = entry_from

        listbox_from = tk.Listbox(left_frame, selectmode=tk.SINGLE, height=5, width=10, font=("Helvetica", 12))
        for unit in units:
            listbox_from.insert(tk.END, unit)
        listbox_from.pack(pady=5)
        listbox_from.selection_set(0)
        self.listbox_from[category] = listbox_from

        equal_label = tk.Label(content_frame, text="=", font=("Helvetica", 20, "bold"), bg="#f0f0f0")
        equal_label.grid(row=0, column=1, padx=10, sticky="ns")

        #Правая часть окна
        right_frame = tk.Frame(content_frame, bg="#f0f0f0")
        right_frame.grid(row=0, column=2, padx=10, pady=5, sticky="n")
        tk.Label(right_frame, text="Преобразованная величина", font=("Helvetica", 14, "bold"), bg="#f0f0f0").pack()
        entry_to = tk.Entry(right_frame, width=15, font=("Helvetica", 14), state="readonly", justify="center")
        entry_to.pack(pady=5)
        self.entry_to[category] = entry_to

        listbox_to = tk.Listbox(right_frame, selectmode=tk.SINGLE, height=5, width=10, font=("Helvetica", 12))
        for unit in units:
            listbox_to.insert(tk.END, unit)
        listbox_to.pack(pady=5)
        listbox_to.selection_set(1)
        self.listbox_to[category] = listbox_to

        #Кнопка конвертации
        button = tk.Button(content_frame, text="Конвертировать", font=("Helvetica", 14),
                          command=lambda: self.convert_units(category))
        button.grid(row=1, column=0, columnspan=3, pady=20)

        result_lbl = tk.Label(frame, text="", fg="purple", font=("Helvetica", 12, "bold"))
        result_lbl.pack(pady=10)
        self.result_label[category] = result_lbl

    def convert_units(self, category):
        try:
            value_str = self.entry_from[category].get().strip()
            if not value_str:
                raise ValueError("Поле ввода пусто")

            value = float(value_str)
            from_unit = self.listbox_from[category].get(tk.ACTIVE)
            to_unit = self.listbox_to[category].get(tk.ACTIVE)
            result = convert(category, from_unit, to_unit, value)

            entry_to = self.entry_to[category]
            entry_to.config(state="normal")
            entry_to.delete(0, tk.END)
            entry_to.insert(0, f"{result:.6g}")
            entry_to.config(state="readonly")

            self.result_label[category].config(
                text=f"Результат: {value} {from_unit} = {result:.6g} {to_unit}"
            )

        except ValueError as e:
            if "could not convert" in str(e):
                messagebox.showerror("Ошибка", "Введите корректное число!")
            else:
                messagebox.showerror("Ошибка", str(e))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {e}")

    def show_about(self):
        messagebox.showinfo(
            "О программе",
            "Лабораторная работа №3\n"
            "Поддерживаемые величины:\n"
            "Длина, Масса, Время, Сила тока, Термодинамическая температура"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()