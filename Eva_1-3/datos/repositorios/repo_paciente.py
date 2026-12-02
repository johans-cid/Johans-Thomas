from datos.modelos.paciente import Paciente
from datos.modelos.persona import Persona
from auxiliares import mensaje_error


def listado_pacientes_habilitados():
    try:
        pacientes = Paciente.select().join(Persona).where(Persona.habilitado == True)
        if pacientes:
            return pacientes
    except Exception as error:
        print(f'{mensaje_error}{error}')


def listado_pacientes_deshabilitados():
    try:
        pacientes = Paciente.select().join(Persona).where(Persona.habilitado == False)
        if pacientes:
            return pacientes
    except Exception as error:
        print(f'{mensaje_error}{error}')


def listado_pacientes():
    try:
        pacientes = Paciente.select().join(Persona)
        if pacientes:
            return pacientes
    except Exception as error:
        print(f'{mensaje_error}{error}')


def obtener_paciente_run(run_paciente):
    try:
        paciente = Paciente.select().join(Persona).where(
            (Paciente.run == run_paciente) & (Persona.habilitado == True)).first()
        if paciente:
            return paciente
    except Exception as error:
        print(f'{mensaje_error}{error}')


def guardar_paciente(paciente: Paciente, nuevo=False):
    # Igual que en Persona: el RUN no es autoincremental
    try:
        respuesta = paciente.save(force_insert=nuevo)
        if respuesta == 1:
            print(f'Se ha guardado con éxito, RUN: {paciente.run_id}')
        return respuesta
    except Exception as error:
        print(f'{mensaje_error}{error}')


def eliminar_paciente(run: str) -> int:
    try:
        return Paciente.delete().where(Paciente.run == run).execute()
    except Exception as error:
        print(f'{mensaje_error}{error}')
        return 0
