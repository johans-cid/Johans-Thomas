from datos.modelos.persona import Persona
from auxiliares import mensaje_error


def listado_personas():
    try:
        personas = Persona.select().where(Persona.habilitado == True)
        if personas:
            return personas
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_persona(run: str) -> Persona | None:
    try:
        persona = Persona.select().where(Persona.run == run).first()
        if persona:
            return persona
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_persona(persona: Persona, nuevo=False):
    # El RUN es la llave primaria y no es autoincremental, por eso al
    # registrar una persona nueva hay que forzar el INSERT (force_insert)
    try:
        respuesta = persona.save(force_insert=nuevo)
        if respuesta == 1:
            print(f'Se ha guardado con éxito: {persona.run}')
        return respuesta
    except Exception as error:
        print(f'{mensaje_error}{error}')


def eliminar_persona(run: str) -> int:
    try:
        return Persona.delete().where(Persona.run == run).execute()
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return 0
