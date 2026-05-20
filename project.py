import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

window = tk.Tk()
window.title("Мой бюджет")
window.geometry("1000x800")
window.configure(bg='#FFFAFA')


LIGHT_THEME = {
    'bg': '#FFFAFA',                
    'fg': '#333333',                
    'entry_bg': '#FFFFFF',
    'entry_fg': '#333333',
    'listbox_bg': '#FFFFFF',
    'listbox_fg': '#333333',
    'btn_bg': '#F0EAD6',            
    'btn_fg': '#333333',
    'add_btn_bg': '#6B8E7A',        
    'add_btn_fg': 'white',
    'chart_btn_bg': '#6BA3B8',      
    'chart_btn_fg': 'white',
    'delete_btn_bg': '#D4946A',     
    'delete_btn_fg': 'white',
    'clear_btn_bg': '#B06A6A',      
    'clear_btn_fg': 'white',
}

DARK_THEME = {
    'bg': '#2E2E2E',
    'fg': '#EEEEEE',
    'entry_bg': '#3C3C3C',
    'entry_fg': '#EEEEEE',
    'listbox_bg': '#3C3C3C',
    'listbox_fg': '#EEEEEE',
    'btn_bg': '#555555',
    'btn_fg': '#EEEEEE',
    'add_btn_bg': '#5E7A68',
    'add_btn_fg': 'white',
    'chart_btn_bg': '#4F7D8E',
    'chart_btn_fg': 'white',
    'delete_btn_bg': '#A6744F',
    'delete_btn_fg': 'white',
    'clear_btn_bg': '#8B5A5A',
    'clear_btn_fg': 'white',
}

current_theme = LIGHT_THEME


FONT_TITLE = ("Times New Roman", 21, "bold")
FONT_LABEL = ("Times New Roman", 13)
FONT_ENTRY = ("Times New Roman", 13)
FONT_BTN   = ("Times New Roman", 12, "bold")
FONT_LIST  = ("Times New Roman", 13)
FONT_SMALL_BTN = ("Times New Roman", 11)


budget = {}


def apply_theme(theme):
    window.configure(bg=theme['bg'])
    frame_input.configure(bg=theme['bg'])
    frame_quick.configure(bg=theme['bg'])
    frame_btns.configure(bg=theme['bg'])
    frame_actions.configure(bg=theme['bg'])

    title_label.configure(bg=theme['bg'], fg=theme['fg'])

    for child in frame_input.winfo_children():
        if isinstance(child, tk.Label):
            child.configure(bg=theme['bg'], fg=theme['fg'])

    entry_category.configure(bg=theme['entry_bg'], fg=theme['entry_fg'],
                             insertbackground=theme['entry_fg'])
    entry_amount.configure(bg=theme['entry_bg'], fg=theme['entry_fg'],
                           insertbackground=theme['entry_fg'])

    btn_add.configure(bg=theme['add_btn_bg'], fg=theme['add_btn_fg'])
    quick_label.configure(bg=theme['bg'], fg=theme['fg'])

    for btn in frame_btns.winfo_children():
        btn.configure(bg=theme['btn_bg'], fg=theme['btn_fg'])

    listbox.configure(bg=theme['listbox_bg'], fg=theme['listbox_fg'])

    btn_chart.configure(bg=theme['chart_btn_bg'], fg=theme['chart_btn_fg'])
    btn_delete.configure(bg=theme['delete_btn_bg'], fg=theme['delete_btn_fg'])
    btn_clear.configure(bg=theme['clear_btn_bg'], fg=theme['clear_btn_fg'])

    theme_btn.configure(bg=theme['btn_bg'], fg=theme['btn_fg'])

def toggle_theme():
    global current_theme
    if current_theme == LIGHT_THEME:
        current_theme = DARK_THEME
        theme_btn.configure(text="Светлая тема")
    else:
        current_theme = LIGHT_THEME
        theme_btn.configure(text="Тёмная тема")
    apply_theme(current_theme)

def add_item():
    cat = entry_category.get().strip()
    amt = entry_amount.get().strip()
    if not cat or not amt:
        messagebox.showwarning("Ошибка", "Введи и категорию, и сумму!")
        return
    try:
        amt = float(amt)
    except ValueError:
        messagebox.showwarning("Ошибка", "Сумма должна быть числом!")
        return
    if amt <= 0:
        messagebox.showwarning("Ошибка", "Сумма должна быть больше нуля!")
        return

    budget[cat] = amt
    update_listbox()
    entry_category.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

def update_listbox():
    listbox.delete(0, tk.END)
    for cat, amt in budget.items():
        listbox.insert(tk.END, f"{cat}: {amt:,.2f} руб.".replace(",", " "))

def delete_selected():
    selection = listbox.curselection()
    if not selection:
        messagebox.showwarning("Ошибка", "Выбери, что удалить!")
        return
    text = listbox.get(selection[0])
    cat = text.split(":")[0].strip()
    if cat in budget:
        del budget[cat]
        update_listbox()

def clear_all():
    if budget and messagebox.askyesno("Удалить все данные?"):
        budget.clear()
        update_listbox()

def show_chart():
    if not budget:
        messagebox.showwarning("Сначала добавь хотя бы одну категорию!")
        return

    cats = list(budget.keys())
    amounts = list(budget.values())

    if current_theme == DARK_THEME:
        plt.style.use('dark_background')
    else:
        plt.style.use('default')

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.pie(amounts, labels=cats, autopct='%1.1f%%', startangle=90,
           textprops={'fontsize': 12})
    ax.set_title("Распределение бюджета", fontsize=16, fontweight='bold')
    ax.axis('equal')

    mng = plt.get_current_fig_manager()
    try:
        mng.window.geometry("900x700")
    except:
        pass

    plt.tight_layout()
    plt.show()


title_label = tk.Label(window, text="ЛИЧНЫЙ КАБИНЕТ БЮДЖЕТА",
                       font=FONT_TITLE, bg=LIGHT_THEME['bg'], fg=LIGHT_THEME['fg'])
title_label.pack(pady=15)

frame_input = tk.Frame(window, bg=LIGHT_THEME['bg'])
frame_input.pack(pady=10)

tk.Label(frame_input, text="Категория:", font=FONT_LABEL,
         bg=LIGHT_THEME['bg'], fg=LIGHT_THEME['fg']).grid(
    row=0, column=0, sticky="e", padx=10, pady=8)
entry_category = tk.Entry(frame_input, font=FONT_ENTRY, width=30,
                          bg='white', fg='black')
entry_category.grid(row=0, column=1, padx=10, pady=8)

tk.Label(frame_input, text="Сумма (руб):", font=FONT_LABEL,
         bg=LIGHT_THEME['bg'], fg=LIGHT_THEME['fg']).grid(
    row=1, column=0, sticky="e", padx=10, pady=8)
entry_amount = tk.Entry(frame_input, font=FONT_ENTRY, width=30,
                        bg='white', fg='black')
entry_amount.grid(row=1, column=1, padx=10, pady=8)

btn_add = tk.Button(frame_input, text="ДОБАВИТЬ", command=add_item,
                    font=FONT_BTN, width=18, height=2)
btn_add.grid(row=2, column=0, columnspan=2, pady=15)

frame_quick = tk.Frame(window, bg=LIGHT_THEME['bg'])
frame_quick.pack(pady=10)
quick_label = tk.Label(frame_quick, text="Быстрые категории:",
                       font=FONT_LABEL, bg=LIGHT_THEME['bg'], fg=LIGHT_THEME['fg'])
quick_label.pack()

examples = [("Чистая прибыль", ""), ("Развлечения", ""), ("Еда", ""),
            ("Транспорт", ""), ("Долги", "")]

frame_btns = tk.Frame(frame_quick, bg=LIGHT_THEME['bg'])
frame_btns.pack(pady=8)

for cat, amt in examples:
    btn = tk.Button(frame_btns, text=cat,
                    command=lambda c=cat: (entry_category.delete(0, tk.END),
                                           entry_category.insert(0, c)),
                    font=FONT_SMALL_BTN, width=16, height=2)
    btn.pack(side=tk.LEFT, padx=6)

listbox = tk.Listbox(window, font=FONT_LIST, width=55, height=10)
listbox.pack(pady=15)

frame_actions = tk.Frame(window, bg=LIGHT_THEME['bg'])
frame_actions.pack(pady=15)

btn_chart = tk.Button(frame_actions, text="ПОКАЗАТЬ ДИАГРАММУ", command=show_chart,
                      font=FONT_BTN, width=22, height=2)
btn_chart.pack(side=tk.LEFT, padx=10)

btn_delete = tk.Button(frame_actions, text="УДАЛИТЬ ВЫБРАННОЕ", command=delete_selected,
                       font=FONT_BTN, width=20, height=2)
btn_delete.pack(side=tk.LEFT, padx=10)

btn_clear = tk.Button(frame_actions, text="ОЧИСТИТЬ ВСЁ", command=clear_all,
                      font=FONT_BTN, width=20, height=2)
btn_clear.pack(side=tk.LEFT, padx=10)

theme_btn = tk.Button(window, text="Тёмная тема", command=toggle_theme,
                      font=FONT_SMALL_BTN, width=18, height=2)
theme_btn.pack(pady=15)


apply_theme(LIGHT_THEME)

window.mainloop()