from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_stazioni():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = "SELECT * FROM stazione"
                cursor.execute(query)
                result = []
                for row in cursor:
                    stazione = Stazione(**row)
                    result.append(stazione)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_all_stazioni(year : int):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """ SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva
                            FROM stazione s, tratta t
                            WHERE t.anno <= %s AND (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                            ORDER BY s.nome """
                cursor.execute(query, (year,))
                stazioni = {}
                for row in cursor:
                    stazioni[row["id"]] = Stazione(**row)
                return stazioni
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_tratte(stazioni, year: int):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """ SELECT id_stazione1, id_stazione2, distanza, tipo, durata 
                            FROM tratta 
                            WHERE anno <= %s """
                cursor.execute(query, (year,))
                tratte = {}
                for row in cursor:
                    s1 = stazioni.get(row["id_stazione1"])  # Mi prendo gli oggetti Stazione
                    s2 = stazioni.get(row["id_stazione2"])

                    if s1 is not None and s2 is not None and (s1, s2) not in tratte: # Serve per controllare che siano nodi effettivi del grafo
                        tratte[s1, s2] = Tratta(s1, s2, float(row["distanza"]), row["tipo"], row["durata"])
                return tratte
            finally:
                cursor.close()
        finally:
            conn.close()
