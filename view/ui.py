import tkinter as tk
from tkinter import messagebox


class UI:
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller

        self._build_ui()

    # ──────────────────────────────────────────
    # Construction de l'interface
    # ──────────────────────────────────────────

    def _build_ui(self):
        self.root.title("Projet RO - MultiGraph Dijkstra")
        self.root.geometry("520x600")
        self.root.configure(bg="#f5f5f5")

        tk.Label(
            self.root,
            text="MultiGraph – Plus court chemin",
            font=("Arial", 14, "bold"),
            bg="#f5f5f5"
        ).pack(pady=10)

        self._frame_sommet()
        self._frame_arete()
        self._frame_calcul()
        self._label_resultat()
        self._bouton_reset()

    def _frame_sommet(self):
        frame = tk.LabelFrame(self.root, text="📍 Ajouter Sommet",
                              padx=10, pady=10)
        frame.pack(fill="x", padx=20, pady=5)

        self.entry_sommet = tk.Entry(frame)
        self.entry_sommet.pack(side="left", expand=True, fill="x")

        tk.Button(
            frame, text="Ajouter", bg="#4CAF50", fg="white",
            command=self._on_ajouter_sommet
        ).pack(side="right")

    def _frame_arete(self):
        frame = tk.LabelFrame(self.root, text="🔗 Ajouter Arête",
                              padx=10, pady=10)
        frame.pack(fill="x", padx=20, pady=5)

        self.entry_s1 = tk.Entry(frame)
        self.entry_s1.insert(0, "Sommet 1")
        self.entry_s1.pack(fill="x", pady=2)

        self.entry_s2 = tk.Entry(frame)
        self.entry_s2.insert(0, "Sommet 2")
        self.entry_s2.pack(fill="x", pady=2)

        self.entry_poids = tk.Entry(frame)
        self.entry_poids.insert(0, "Poids")
        self.entry_poids.pack(fill="x", pady=2)

        tk.Button(
            frame, text="Ajouter Arête", bg="#2196F3", fg="white",
            command=self._on_ajouter_arete
        ).pack(pady=5)

    def _frame_calcul(self):
        frame = tk.LabelFrame(self.root, text="🚀 Calculer Chemin",
                              padx=10, pady=10)
        frame.pack(fill="x", padx=20, pady=5)

        self.entry_depart = tk.Entry(frame)
        self.entry_depart.insert(0, "Départ")
        self.entry_depart.pack(fill="x", pady=2)

        self.entry_arrivee = tk.Entry(frame)
        self.entry_arrivee.insert(0, "Arrivée")
        self.entry_arrivee.pack(fill="x", pady=2)

        tk.Button(
            frame, text="Calculer", bg="#FF9800", fg="white",
            command=self._on_calculer
        ).pack(pady=5)

    def _label_resultat(self):
        self.label_resultat = tk.Label(
            self.root, text="",
            font=("Arial", 12), bg="#f5f5f5"
        )
        self.label_resultat.pack(pady=10)

    def _bouton_reset(self):
        tk.Button(
            self.root, text="RESET GRAPHE", bg="red", fg="white",
            command=self.controller.reset_graphe
        ).pack(pady=10)

    # ──────────────────────────────────────────
    # Handlers (pont vers le contrôleur)
    # ──────────────────────────────────────────

    def _on_ajouter_sommet(self):
        s = self.entry_sommet.get().strip()
        self.controller.ajouter_sommet(s)
        self.entry_sommet.delete(0, tk.END)

    def _on_ajouter_arete(self):
        s1 = self.entry_s1.get().strip()
        s2 = self.entry_s2.get().strip()
        poids = self.entry_poids.get().strip()
        self.controller.ajouter_arete(s1, s2, poids)

    def _on_calculer(self):
        depart = self.entry_depart.get().strip()
        arrivee = self.entry_arrivee.get().strip()
        self.controller.calculer_chemin(depart, arrivee)

    # ──────────────────────────────────────────
    # Méthodes appelées par le contrôleur
    # ──────────────────────────────────────────

    def afficher_resultat(self, chemin, distance):
        self.label_resultat.config(
            text=f"Chemin : {' → '.join(chemin)}\nDistance : {distance}"
        )

    def clear_resultat(self):
        self.label_resultat.config(text="")

    def show_info(self, titre, message):
        messagebox.showinfo(titre, message)

    def show_warning(self, titre, message):
        messagebox.showwarning(titre, message)

    def show_error(self, titre, message):
        messagebox.showerror(titre, message)