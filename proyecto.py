import tkinter as tk
from tkinter import messagebox
import numpy as np
import scipy.linalg

def resolver_lu():
    try:
        n = int(entry_n.get())
        a_str = entry_a.get("1.0", tk.END).split()
        b_str = entry_b.get("1.0", tk.END).split()
        
        A = np.array([float(x) for x in a_str]).reshape((n, n))
        B = np.array([float(x) for x in b_str])
        
        P, L, U = scipy.linalg.lu(A)
        y = scipy.linalg.solve_triangular(L, np.dot(P.T, B), lower=True)
        x = scipy.linalg.solve_triangular(U, y)
        
        messagebox.showinfo("Resultado", f"Solución X:\n{x}")
    except Exception as e:
        messagebox.showerror("Error", f"Verifica los datos: {e}")

root = tk.Tk()
root.title("Solver LU")

tk.Label(root, text="Dimensión (n):").pack()
entry_n = tk.Entry(root)
entry_n.pack()

tk.Label(root, text="Matriz A (fila por fila, separados por espacios):").pack()
entry_a = tk.Text(root, height=5, width=30)
entry_a.pack()

tk.Label(root, text="Vector B (separados por espacios):").pack()
entry_b = tk.Text(root, height=2, width=30)
entry_b.pack()

tk.Button(root, text="Resolver", command=resolver_lu).pack()
root.mainloop()
