from dataclasses import dataclass

@dataclass
class Vacante:
    id: str
    area: str
    municipio: str
    establecimiento: str
    sede: str