import networkx as nx
from networkx.classes import neighbors

from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = {}
        self.tratte = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()  # Prima pulisco il grafo
        self.stazioni = DAO.get_all_stazioni(year)
        self.tratte = DAO.get_tratte(self.stazioni, year)

        self.G.add_nodes_from(self.stazioni.values())

        self.G.add_edges_from([(t.s1, t.s2) for t in self.tratte.values()])



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))  # Restituisco la lunghezza della lista di vicini del nodo passato


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        components = list(nx.connected_components(self.G))
        return len(components)


    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a = self.get_reachable_dfs(start)
        b = self.get_reachable_bfs(start)
        c = self.get_reachable_iterative(start)
        d = self.get_reachable_recursive(start)

        if a == b:    # Confronto tra le 2 tecniche
            print("Le due tecniche sono equivalenti")
        else:
            print("Le due tecniche NON sono equivalenti")

        return a


    def get_reachable_dfs(self, start):
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes())

        if start not in nodes:
            nodes.remove(start)
        return nodes


    def get_reachable_bfs(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())

        if start not in nodes:
            nodes.remove(start)
        return nodes


    def get_reachable_iterative(self, start):
        visited = []
        to_be_visited = []

        visited.append(start)
        to_be_visited.extend(self.G.neighbors(start))

        while to_be_visited:
            temp = to_be_visited.pop(0)

            visited.append(temp)

            neighbors = list(self.G.neighbors(temp))

            neighbors = [n for n in neighbors if n not in visited]

            neighbors = [n for n in neighbors if n not in to_be_visited]

            to_be_visited.extend(neighbors)

        if start in visited:
            visited.remove(start)
        return visited



    def get_reachable_recursive(self, start):
        visitati = set()  # Insieme che uso per tener traccia dei nodi già visitati
        elenco_nodi = []  # Lista che terrà in ordine i nodi dell'albero di visita

        def ricorsione(nodo):
            visitati.add(nodo)  # Mi ricordo che ho visitato quel nodo
            elenco_nodi.append(nodo)  # Aggiungo il nodo alla lista di nodi visitati in ordine
            # Prendo tutti i vicini del nodo in questione
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:  # Se il vicino non è già stato visitato
                    ricorsione(vicino)  # Ricorro

        ricorsione(start)  # Faccio partire la ricorsione
        return elenco_nodi[1:]