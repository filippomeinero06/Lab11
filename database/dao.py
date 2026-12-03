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
    def get_stazioni_tratte(year : int):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = "SELECT id_stazione1, id_stazione2 FROM tratta WHERE anno <= %s"
                cursor.execute(query, (year,))
                result = set()  # Uso un set in modo da escludere i duplicati
                for row in cursor:
                    id_stazione1 = row["id_stazione1"]
                    id_stazione2 = row["id_stazione2"]
                    result.add(id_stazione1)
                    result.add(id_stazione2)
                return list(result) # Prima di restituirlo lo trasformo in una lista
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_tratte(year: int):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = "SELECT * FROM tratta WHERE anno <= %s"
                cursor.execute(query, (year,))
                result = []
                for row in cursor:
                    tratta = Tratta(**row)
                    result.append(tratta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()
