from tkinter import *
from tkinter import ttk, messagebox


def berechne_bmi():
    """BMI berechnen und Ergebnis anzeigen."""
    gewicht_str = gewicht_entry.get()
    groesse_str = groesse_entry.get()

    # Platzhaltertext ignorieren
    if gewicht_str in ("", "z.B. 70") or groesse_str in ("", "z.B. 175 oder 1.75"):
        messagebox.showwarning("Eingabe fehlt", "Bitte Gewicht und Größe eingeben.")
        return

    try:
        gewicht = float(gewicht_str.replace(",", "."))
        groesse = float(groesse_str.replace(",", "."))
    except ValueError:
        messagebox.showerror("Fehler", "Bitte gültige Zahlen eingeben.")
        return

    # Falls Größe in cm angegeben wurde, in Meter umrechnen
    if groesse > 3:
        groesse = groesse / 100

    if groesse <= 0 or gewicht <= 0:
        messagebox.showerror("Fehler", "Gewicht und Größe müssen positiv sein.")
        return

    bmi = gewicht / (groesse ** 2)

    geschlecht = geschlecht_var.get()
    if geschlecht == "Männlich":
        if bmi < 20:
            kategorie = "Untergewicht"
        elif bmi < 25:
            kategorie = "Normalgewicht"
        elif bmi < 30:
            kategorie = "Übergewicht"
        else:
            kategorie = "Adipositas"
    else:
        if bmi < 19:
            kategorie = "Untergewicht"
        elif bmi < 24:
            kategorie = "Normalgewicht"
        elif bmi < 30:
            kategorie = "Übergewicht"
        else:
            kategorie = "Adipositas"

    messagebox.showinfo(
        "Ergebnis",
        f"Dein BMI beträgt: {bmi:.1f}\nKategorie ({geschlecht}): {kategorie}"
    )


def zuruecksetzen():
    """Eingabefelder zurücksetzen und Platzhalter wiederherstellen."""
    gewicht_entry.delete(0, END)
    groesse_entry.delete(0, END)
    setze_platzhalter(gewicht_entry, "z.B. 70")
    setze_platzhalter(groesse_entry, "z.B. 175 oder 1.75")
    geschlecht_var.set("Männlich")


def setze_platzhalter(entry, text):
    """Platzhaltertext in ein Entry-Feld setzen."""
    entry.insert(0, text)
    entry.config(foreground="gray")


def bei_fokus_rein(event, platzhalter):
    """Platzhaltertext entfernen, wenn das Feld fokussiert wird."""
    if event.widget.get() == platzhalter:
        event.widget.delete(0, END)
        event.widget.config(foreground="black")


def bei_fokus_raus(event, platzhalter):
    """Platzhaltertext wiederherstellen, wenn das Feld leer ist."""
    if event.widget.get() == "":
        setze_platzhalter(event.widget, platzhalter)


# --- Fenster erstellen ---
fenster = Tk()
fenster.title("BMI-Rechner")
fenster.configure(bg="#F5F5F7")
fenster.resizable(False, False)

# --- Style konfigurieren ---
style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#F5F5F7")
style.configure("TLabel", background="#F5F5F7", font=("Helvetica", 13))
style.configure("Title.TLabel", background="#F5F5F7", font=("Helvetica", 22, "bold"))
style.configure("Hinweis.TLabel", background="#F5F5F7", font=("Helvetica", 10),
                foreground="#888888")
style.configure("TCombobox", font=("Helvetica", 13))

# --- Hauptrahmen ---
rahmen = ttk.Frame(fenster, padding=30)
rahmen.pack(fill=BOTH, expand=True)

# --- Titel ---
titel_frame = ttk.Frame(rahmen)
titel_frame.pack(pady=(0, 20))
titel_label = ttk.Label(titel_frame, text="\U0001F5A9  BMI-Rechner", style="Title.TLabel")
titel_label.pack()

# --- Gewicht ---
gewicht_label = ttk.Label(rahmen, text="Gewicht (kg)")
gewicht_label.pack(anchor=W, pady=(10, 5))

gewicht_entry = ttk.Entry(rahmen, width=35, font=("Helvetica", 13))
gewicht_entry.pack(fill=X, ipady=8)
setze_platzhalter(gewicht_entry, "z.B. 70")
gewicht_entry.bind("<FocusIn>", lambda e: bei_fokus_rein(e, "z.B. 70"))
gewicht_entry.bind("<FocusOut>", lambda e: bei_fokus_raus(e, "z.B. 70"))

# --- Größe ---
groesse_label = ttk.Label(rahmen, text="Größe (cm oder m)")
groesse_label.pack(anchor=W, pady=(20, 5))

groesse_entry = ttk.Entry(rahmen, width=35, font=("Helvetica", 13))
groesse_entry.pack(fill=X, ipady=8)
setze_platzhalter(groesse_entry, "z.B. 175 oder 1.75")
groesse_entry.bind("<FocusIn>", lambda e: bei_fokus_rein(e, "z.B. 175 oder 1.75"))
groesse_entry.bind("<FocusOut>", lambda e: bei_fokus_raus(e, "z.B. 175 oder 1.75"))

# --- Geschlecht ---
geschlecht_label = ttk.Label(rahmen, text="Geschlecht")
geschlecht_label.pack(anchor=W, pady=(20, 5))

geschlecht_var = StringVar(value="Männlich")
geschlecht_dropdown = ttk.Combobox(
    rahmen, textvariable=geschlecht_var,
    values=["Männlich", "Weiblich"], state="readonly",
    font=("Helvetica", 13)
)
geschlecht_dropdown.pack(fill=X, ipady=8)

# --- Buttons ---
button_frame = ttk.Frame(rahmen)
button_frame.pack(fill=X, pady=(25, 10))

berechnen_btn = Button(
    button_frame, text="Berechnen", command=berechne_bmi,
    bg="#5046E5", fg="white", font=("Helvetica", 13, "bold"),
    relief=FLAT, padx=30, pady=10, cursor="hand2",
    activebackground="#3D35C2", activeforeground="white"
)
berechnen_btn.pack(side=LEFT, expand=True, fill=X, padx=(0, 5))

zuruecksetzen_btn = Button(
    button_frame, text="Zurücksetzen", command=zuruecksetzen,
    bg="#E8E8E8", fg="#333333", font=("Helvetica", 13),
    relief=FLAT, padx=30, pady=10, cursor="hand2",
    activebackground="#D0D0D0", activeforeground="#333333"
)
zuruecksetzen_btn.pack(side=LEFT, expand=True, fill=X, padx=(5, 0))

# --- Hinweistext ---
hinweis_label = ttk.Label(
    rahmen,
    text="Der BMI ist nur ein Richtwert. Konsultieren Sie einen Arzt\nfür eine genaue Beurteilung.",
    style="Hinweis.TLabel",
    justify=CENTER,
    anchor=CENTER
)
hinweis_label.pack(pady=(15, 0), fill=X)

# --- Fenster zentrieren ---
fenster.update_idletasks()
breite = fenster.winfo_width()
hoehe = fenster.winfo_height()
x = (fenster.winfo_screenwidth() // 2) - (breite // 2)
y = (fenster.winfo_screenheight() // 2) - (hoehe // 2)
fenster.geometry(f"+{x}+{y}")

# --- Ereignisschleife starten ---
fenster.mainloop()