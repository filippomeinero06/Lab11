import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

        self._lista_stazioni = None
        self._dizionario_stazioni = {}

        self.popola_stazioni()

        self._tratte = None

        self._nodi = []

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """

        self.G.clear()  # Prima pulisco il grafo
        self._nodi = []
        id_nodi = DAO.get_stazioni_tratte(year) # Id delle stazioni collegate da almento 1 tratta

        for stazione in self._lista_stazioni:
            if stazione.id in id_nodi:  # Allora quella stazione è un nodo
                self._nodi.append(stazione)

        self.G.add_nodes_from(self._nodi)  # Aggiungo i nodi al grafo

        self._tratte = DAO.get_tratte(year)  # Mi prendo le tratte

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
        a = self.get_reachable_dfs_tree(start)
        b = self.get_reachable_recursive(start)

        if a == b:    # Confronto tra le 2 tecniche
            print("Le due tecniche sono equivalenti")
        else:
            print("Le due tecniche NON sono equivalenti")

        return a


    def get_reachable_dfs_tree(self, start):
        result = []

        albero = nx.dfs_tree(self.G, start)
        for node in albero:
            result.append(node)
        return result[1:]   # Escludo la prima stazione che è quella sorgente (start)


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