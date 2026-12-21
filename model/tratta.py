from dataclasses import dataclass
import datetime
from model.stazione import Stazione


@dataclass
class Tratta:
    s1 : Stazione
    s2 : Stazione
    distanza : float = 0.0
    tipo : str = "locale"
    durata : datetime.timedelta = datetime.timedelta(0)

    def __str__(self):
        return f"Tratta: {self.s1.nome} - {self.s2.nome} Distanza: {self.distanza} km, Tipo: {self.tipo}, Tempo: {self.durata}"

    def __repr__(self):
        return f"Tratta: {self.s1.nome} - {self.s2.nome} Distanza: {self.distanza} km, Tipo: {self.tipo}, Tempo: {self.durata}"

    def __hash__(self):
        return hash(self.id)

