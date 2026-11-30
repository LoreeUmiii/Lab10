import mysql

from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_all_filiali():
        # Restituisce tutte le filiali presenti nel database
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("Errore nel database ")
            return result
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(row["id"],row["codice"],row["nome"],row["citta"],
                                  row["provincia"],row["latitudine"],row["longitudine"])
                result.append(filiale) # Oggetto filiale a cui accedo tramite property

        except Exception as e:
            print(f"Errore durante l'esecuzione della query: {e}")
            return result

        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_collegamenti_filiali():
        cnx = DBConnect.get_connection()
        result = []
        collegamento = {}

        if cnx is None:
            print("Errore nella connessione al database ")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS id_f1,
                          GREATEST(id_filiale_origine, id_filiale_destinazione) AS id_f2,
                          AVG(importo) AS importo_medio, SUM(importo) AS importo_totale,
                          COUNT(*) AS num_bonifici
                    FROM bonifico
                    WHERE id_filiale_origine <> id_filiale_destinazione
                    GROUP BY id_f1, id_f2
        """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append({
                    "id_f1":row["id_f1"], "id_f2":row["id_f2"], "importo_medio":row["importo_medio"],
                    "importo_totale":row["importo_totale"], "num_bonifici":row["num_bonifici"]
                })

        except Exception as e:
            print(f"Errore nell'esecuzione della query: {e} ")
            return result

        finally:
            cursor.close()
            cnx.close()

        return result



