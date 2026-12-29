import tkinter as tk
from tkinter import ttk
import tabviews as v


def main():
    window = tk.Tk()
    window.title("WAV Audio Analyzer")
    label = tk.Label(window, text="WAV Audio Analyzer")
    label.pack()

    notebook = ttk.Notebook(window)
    notebook.add(v.get_gain_tab(notebook), text="Avg gain")
    notebook.add(v.get_psd_tab(notebook), text="Avg PSD")
    notebook.add(v.get_psd_channels_tab(notebook), text="Channels PSD")
    notebook.pack()

    window.mainloop()


if __name__ == '__main__':
    main()
