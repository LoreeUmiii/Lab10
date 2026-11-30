import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        valore = self._view.importo_medio_minimo.value
        if not float(valore) or valore is None:
            print(f"Errore nel valore inserito {e}")
            return

        try:
            max_valore = float(valore.strip().replace(",","."))
        except Exception as e:
            print(f"Errore nel valore inserito {e}")
            return

        self._model.costruisci_grafo(max_valore)

        self._view.lista_visualizzazione.controls.clear()

        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero Filiali: {num_nodi}"))

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {num_archi}"))

        archi = self._model.get_all_edges()
        i = 0
        for u, v, data in archi:

            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{i+1}){u} -> {v} | -- Importo medio per bonifico: € {data["weigth"]:.2f}"))
        self._view.update()