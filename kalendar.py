import tkinter as tk
import calendar
import datetime
dnes = datetime.date.today()

okno = tk.Tk()
nadpis = tk.Label(okno, text=f"{dnes.month}/{dnes.year}", font=("Arial", 24, "bold"), fg="blue")
nadpis.pack(padx=20, pady=20)
okno.title("Kalendar")
okno.mainloop()