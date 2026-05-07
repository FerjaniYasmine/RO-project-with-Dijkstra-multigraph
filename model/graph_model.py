import networkx as nx
import heapq


class GraphModel:
    def __init__(self):
        self.G = nx.MultiGraph()

    def ajouter_sommet(self, s):
        """Ajoute un sommet au graphe. Retourne True si succès, False si vide."""
        if not s:
            return False
        self.G.add_node(s)
        return True

    def ajouter_arete(self, s1, s2, poids):
        """
        Ajoute une arête entre s1 et s2 avec le poids donné.
        Retourne (True, None) si succès, (False, message) si erreur.
        """
        try:
            poids = float(poids)
        except (ValueError, TypeError):
            return False, "Poids invalide"

        # Éviter le doublon exact (même poids)
        for key in self.G.get_edge_data(s1, s2, default={}):
            if self.G[s1][s2][key]['weight'] == poids:
                return False, "Cette arête existe déjà !"

        key = len(self.G.get_edge_data(s1, s2, default={}))
        self.G.add_edge(s1, s2, key=key, weight=poids)
        return True, None

    def dijkstra(self, source, target):
        """
        Calcule le plus court chemin entre source et target (Dijkstra).
        Retourne (chemin, distance) ou (None, inf) si impossible.
        """
        distances = {node: float('inf') for node in self.G.nodes()}
        distances[source] = 0
        prev = {}

        pq = [(0, source)]

        while pq:
            dist, node = heapq.heappop(pq)

            for neighbor in self.G.neighbors(node):
                for key in self.G[node][neighbor]:
                    weight = self.G[node][neighbor][key]['weight']
                    new_dist = dist + weight

                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        prev[neighbor] = node
                        heapq.heappush(pq, (new_dist, neighbor))

        # Reconstruction du chemin
        path = []
        current = target
        while current != source:
            path.append(current)
            current = prev.get(current, None)
            if current is None:
                return None, float('inf')
        path.append(source)
        path.reverse()

        return path, distances[target]

    def reset(self):
        """Vide entièrement le graphe."""
        self.G.clear()

    def get_graph(self):
        """Retourne le graphe NetworkX sous-jacent."""
        return self.G