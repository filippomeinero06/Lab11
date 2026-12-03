import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

        self._lista_stazioni = None
        self._dizionario_stazioni = {}

        self.popola_stazioni()

        self._tratte = None

        self._nodi = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """

        self.G.clear() # Prima pulisco il grafo
        self._nodi = DAO.get_stazioni_tratte(year)

        self.G.add_nodes_from(self._nodi)   # Aggiungo i nodi al grafo

        self.get_tratte(year) # Mi prendo le tratte

        for tratta in self._tratte:
            u = self._dizionario_stazioni[tratta.id_stazione1]
            v = self._dizionario_stazioni[tratta.id_stazione2]
            if self.G.has_edge(u, v):
                pass
            else:
                self.G.add_edge(u, v)




    def popola_stazioni(self):
        if self._lista_stazioni is None:
            self._lista_stazioni = DAO.get_stazioni()

        for stazione in self._lista_stazioni:
            self._dizionario_stazioni[stazione.id] = stazione


    def get_tratte(self, year: int):
        if self._tratte is None:
            self._tratte = DAO.get_tratte(year)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        stazioni_grafo = []
        if self._nodi is not None:
            for id_stazione in self._nodi:
                stazioni_grafo.append(self._dizionario_stazioni[id_stazione])   # Aggiungo gli oggetti Stazione
            return stazioni_grafo
        else:
            return None

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return len(list(self.G.neighbors(node)))    # Restituisco la lunghezza della lista di vicini del nodo passato


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        components = list(nx.connected_components(self.G))
        return len(components)
        # TODO sistemare questa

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

        # TODO
