import matplotlib.pyplot as plt
import networkx as nx

from model.graph_model import GraphModel


class GraphController:
    def __init__(self):
        self.model = GraphModel()
        self.view = None  # sera injecté depuis main.py

    def set_view(self, view):
        """Injecte la référence vers la vue."""
        self.view = view

    # ──────────────────────────────────────────
    # Actions appelées par la vue
    # ──────────────────────────────────────────

    def ajouter_sommet(self, s):
        success = self.model.ajouter_sommet(s)
        if success:
            self.view.show_info("OK", f"Sommet '{s}' ajouté")
        else:
            self.view.show_error("Erreur", "Entrer un nom de sommet valide")

    def ajouter_arete(self, s1, s2, poids):
        success, msg = self.model.ajouter_arete(s1, s2, poids)
        if success:
            self.view.show_info("OK", f"Arête {s1}–{s2} ajoutée (poids={poids})")
        else:
            if msg == "Cette arête existe déjà !":
                self.view.show_warning("Attention", msg)
            else:
                self.view.show_error("Erreur", msg)

    def calculer_chemin(self, depart, arrivee):
        chemin, distance = self.model.dijkstra(depart, arrivee)
        if chemin is None:
            self.view.show_error("Erreur", "Chemin impossible entre ces sommets")
        else:
            self.view.afficher_resultat(chemin, distance)
            self.afficher_graphe(chemin)

    def reset_graphe(self):
        self.model.reset()
        self.view.clear_resultat()
        self.view.show_info("Reset", "Graphe vidé")

    def afficher_graphe(self, chemin=None):
        G = self.model.get_graph()
        pos = nx.spring_layout(G)

        plt.figure(figsize=(8, 6))

        # Noeuds + labels
        nx.draw(G, pos, with_labels=True, node_color='lightblue',
                node_size=700, font_size=11)

        # Arêtes avec courbure pour le multigraphe
        for i, (u, v, key, data) in enumerate(G.edges(keys=True, data=True)):
            nx.draw_networkx_edges(
                G, pos,
                edgelist=[(u, v)],
                connectionstyle=f'arc3,rad={0.1 * (i + 1)}',
                width=2
            )

        # Labels de poids
        edge_labels = {
            (u, v, key): data['weight']
            for u, v, key, data in G.edges(keys=True, data=True)
        }
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

        # Chemin optimal en rouge
        if chemin:
            edges_path = list(zip(chemin, chemin[1:]))
            nx.draw_networkx_edges(
                G, pos,
                edgelist=edges_path,
                edge_color='red',
                width=4
            )

        plt.title("MultiGraph – Plus court chemin (Dijkstra)")
        plt.tight_layout()
        plt.show()