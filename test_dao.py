from database.dao import DAO

tratte = DAO.get_tratte(1956)

for tratta in tratte:
    print(tratta)