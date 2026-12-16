import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa

class K17Neu(WattScene):
    titel, datum = "Induktion", "ab 22.12."
    def construct(self):
        self.abspann(self.titel, datum=self.datum)
        self.wait(0.5)

class K17Alt(K17Neu):
    datum = "ab 11.12."

class K18Neu(K17Neu):
    titel, datum = "Schutzleiter", "ab 29.12."

class K18Alt(K17Neu):
    titel, datum = "Schutzleiter", "ab 15.12."


# 16.12.: Karten ohne Datum (Termine haengen an Ivans Freigabe; ein Datum wurde bei jeder Verschiebung falsch)
class K17Ohne(K17Neu):
    datum = None

class K18Ohne(K18Neu):
    datum = None

class K19Alt(K17Neu):
    titel, datum = "Transformator", "ab 5.1."

class K19Ohne(K19Alt):
    datum = None
