from app.models.materia import Materia


def build_materia(self):
    materia = Materia()
    materia.nombre = 'Algebra y geometria'
    materia.diseno_curricular = 'diseno curricular'
    materia.horas_dictadas = '36'
    materia.promocional = True
    materia.nivel = '1'
    return materia