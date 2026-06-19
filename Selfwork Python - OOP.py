# Esercizi:
#Creare una classe Person , estenderla con due sottoclassi Dipendente e Studente
#Estendere Dipendenti con 2 sottoclassi Docente e Freelance
#Una classe deve essere astratta e ogni classe deve avere delle proprietà specializzanti

from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, nome, cognome):
        self.nome = nome
        self.cognome = cognome
    @abstractmethod
    def presentazione(self):
        pass

class Studente(Person):
    def __init__(self, nome, cognome, facolta):
        super().__init__(nome, cognome)
        self.facolta = facolta

    def presentazione(self):
        print(f"Salve, sono {self.nome} {self.cognome} e sono iscritto a {self.facolta}.")

class Dipendente(Person):
    def __init__(self, nome, cognome, ruolo):
        super().__init__(nome, cognome)
        self.ruolo = ruolo

    def presentazione(self):
        print(f"Salve, sono {self.nome} {self.cognome} e il mio ruolo è {self.ruolo}.")


class Docente(Dipendente):
    def __init__(self, nome, cognome, ruolo, materia):
        super().__init__(nome, cognome, ruolo)
        self.materia = materia

class Freelance(Dipendente):
    def __init__(self, nome, cognome, ruolo, specializzazione):
        super().__init__(nome, cognome, ruolo)
        self.specializzazione = specializzazione
