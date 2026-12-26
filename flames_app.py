"""FLAMES game window, built with Tkinter.

Run:  python flames_app.py
Type two names, press Submit (or Enter) to see the result, Clear to start again.
"""
import tkinter as tk

from flames import flames


class FlamesApp:
    def __init__(self, root):
        root.title("Flames Game")
        root.configure(background="light green")
        root.resizable(False, False)

        def label(text, row, bg):
            tk.Label(root, text=text, fg="black", bg=bg).grid(row=row, column=0, sticky="e", padx=4, pady=3)

        label("Player 1 Name: ", 1, "dark green")
        label("Player 2 Name: ", 2, "dark green")
        label("Relationship Status: ", 4, "red")

        self.player1 = tk.Entry(root)
        self.player2 = tk.Entry(root)
        self.status = tk.StringVar()
        status_box = tk.Entry(root, textvariable=self.status, state="readonly")
        for row, widget in ((1, self.player1), (2, self.player2), (4, status_box)):
            widget.grid(row=row, column=1, ipadx=50, padx=4, pady=3)

        tk.Button(root, text="Submit", bg="red", fg="black",
                  command=self.tell_status).grid(row=3, column=1, pady=3)
        tk.Button(root, text="Clear", bg="red", fg="black",
                  command=self.clear_all).grid(row=5, column=1, pady=3)

        root.bind("<Return>", lambda event: self.tell_status())
        self.player1.focus_set()

    def tell_status(self):
        try:
            self.status.set(flames(self.player1.get(), self.player2.get()))
        except ValueError as exc:
            self.status.set(str(exc))

    def clear_all(self):
        self.player1.delete(0, tk.END)
        self.player2.delete(0, tk.END)
        self.status.set("")
        self.player1.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    FlamesApp(root)
    root.mainloop()
