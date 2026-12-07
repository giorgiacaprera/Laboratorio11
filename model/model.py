import networkx as nx
from database.dao import DAO
from datetime import datetime

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = None
        self.tratte = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.stazioni = DAO.get_all_stazioni(year)
        self.tratte = DAO.get_tratte(self.stazioni, year)
        self.G.clear()
        self.G.add_nodes_fom(self.stazioni.values())
        self.G.add_edges_from([(t.s1, t.s2) for t in self.tratte.values()])

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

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
        tic = datetime.now()
        a = self.get_reachable_dfs(start)
        print(f"DFS: {datetime.now() - tic} - {len(a)}")

        tic = datetime.now()
        b = self.get_reachable_bfs(start)
        print(f"BFS: {datetime.now() - tic} - {len(b)}")

        tic = datetime.now()
        c = self.get_reachable_iterative(start)
        print(f"ITER: {datetime.now() - tic} - {len(c)}")

        tic = datetime.now()
        d = self.get_reachable_recursive(start)
        print(f"REC: {datetime.now() - tic} - {len(d)}")

        return a

    def get_reachable_dfs(self, start):
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_bfs(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        from collections import deque
        visited = []
        to_be_visited = deque()
        visited.append(start)
        to_be_visited.extend(self.G.neighbors(start))

        while to_be_visited:
            temp = to_be_visited.popleft()
            visited.append(temp)
            neighbors = list(self.G.neighbors(temp))
            neighbors = [n for n in neighbors if n not in visited]
            neighbors = [n for n in neighbors if n not in to_be_visited]
            to_be_visited.extend(neighbors)

        if start in visited:
            visited.remove(start)
        return visited

    def get_reachable_recursive(self, start):
        visited = []
        self._recursive_visit(start, visited)
        if start in visited:
            visited.remove(start)
        return visited

    def _recursive_visit(self, node, visited):
        visited.append(node)
        for neigh in self.G.neighbors(node):
            if neigh not in visited:
                self._recursive_visit(neigh, visited)
