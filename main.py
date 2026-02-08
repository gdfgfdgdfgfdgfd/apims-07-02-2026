import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Данные с датчика")
root.geometry("600x500")

frame = tk.Frame(root)
frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)

tree = ttk.Treeview(frame, columns=("№", "Показание"), show="headings", height=12)
tree.heading("№", text="№")
tree.heading("Показание", text="Показание")
tree.column("№", width=40, anchor="center")
tree.column("Показание", width=100, anchor="center")
tree.pack(fill=tk.BOTH, expand=True)


def get_data():
    data = []
    for item in tree.get_children():
        val = tree.item(item)["values"][1]
        try:
            data.append(float(val))
        except:
            data.append(val)
    return data


def show_data(data):
    for item in tree.get_children():
        tree.delete(item)
    for i, val in enumerate(data, 1):
        tree.insert("", tk.END, values=(i, val))


def load_data():
    try:
        with open("dat.txt", "r") as f:
            show_data(f.read().split())
    except:
        show_data([])


def sort_data():
    data = get_data()
    data.sort(reverse=True)
    show_data(data)


def filter_dialog():
    dialog = tk.Toplevel(root)
    dialog.title("Пороговые значения")
    dialog.geometry("250x120")

    tk.Label(dialog, text="Минимум:").grid(row=0, column=0, padx=5, pady=5)
    min_entry = tk.Entry(dialog)
    min_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(dialog, text="Максимум:").grid(row=1, column=0, padx=5, pady=5)
    max_entry = tk.Entry(dialog)
    max_entry.grid(row=1, column=1, padx=5, pady=5)

    def apply():
        try:
            min_val = float(min_entry.get())
            max_val = float(max_entry.get())
            if min_val > max_val:
                return
            data = get_data()
            filtered = []
            outliers = []
            for val in data:
                if isinstance(val, (int, float)) and min_val <= val <= max_val:
                    filtered.append(val)
                elif isinstance(val, (int, float)):
                    outliers.append(val)
                else:
                    filtered.append(val)
            with open("outliers.txt", "w") as f:
                f.write("\n".join(map(str, outliers)))
            with open("data_bez_porog.txt", "w") as f:
                f.write(" ".join(map(str, filtered)))
            show_data(filtered)
            dialog.destroy()
        except:
            pass

    tk.Button(dialog, text="Применить", command=apply).grid(row=2, column=0, columnspan=2, pady=10)


btn_frame = tk.Frame(root)
btn_frame.pack(side=tk.BOTTOM, pady=10)

tk.Button(btn_frame, text="Загрузить", command=load_data, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Сортировать", command=sort_data, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Фильтровать", command=filter_dialog, width=12).pack(side=tk.LEFT, padx=5)

load_data()
root.mainloop()