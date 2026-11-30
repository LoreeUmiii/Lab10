from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self.G.clear()  # Pulisce il grafo precedentemente usato
        self._nodes = []
        self._edges = []

        self._nodes = DAO.get_all_filiali()
        self.G.add_nodes_from(self._nodes)
        id_map = {f.id: f for f in self._nodes}

        collegamenti = DAO.get_collegamenti_filiali()
        for collegamento in collegamenti:
            peso = collegamento["importo_medio"]
            if peso >= threshold:
                u = id_map.get(collegamento["id_f1"])
                v = id_map.get(collegamento["id_f2"])
                if u is not None and v is not None and u != v:
                    self.G.add_edge(u, v, weigth=peso)
                    self._edges.append((u, v, peso))
    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)