from prettytable import PrettyTable

from datos.repositorios.repo_paciente import listado_pacientes_habilitados, guardar_paciente, obtener_paciente_run
from datos.repositorios.repo_persona import guardar_persona
from datos.modelos.paciente import Paciente
from datos.modelos.persona import Persona
from auxiliares import mensaje_error


def procesar_listado_pacientes(tabla: PrettyTable):
    if tabla:
        tabla.field_names = ['RUN', 'Nombre Completo', 'Correo', 'Teléfono', 'Fecha Nacimiento', 'Prioridad']
        lista_pacientes = listado_pacientes_habilitados()
        if lista_pacientes:
            for paciente in lista_pacientes:
                # paciente.run es la ForeignKey hacia Persona
                persona = paciente.run
                nombre_completo = f'{persona.nombre} {persona.apellido}'

                tabla.add_row([
                    persona.run,
                    nombre_completo,
                    persona.correo_electronico,
                    persona.telefono,
                    persona.fecha_nacimiento,
                    paciente.prioridad
                ])
            return tabla


def crear_objeto_paciente(str_run, str_nombre, str_apellido, str_correo, str_telefono, fecha_nacimiento, str_prioridad):
    try:
        # 1° se guarda la Persona (la tabla paciente tiene FOREIGN KEY hacia persona)
        persona = Persona()
        persona.run = str_run
        persona.nombre = str_nombre.title()
        persona.apellido = str_apellido.title()
        persona.correo_electronico = str_correo.lower()
        persona.telefono = str_telefono if str_telefono != '' else None
        persona.fecha_nacimiento = fecha_nacimiento
        persona.habilitado = True
        respuesta = guardar_persona(persona, nuevo=True)

        # 2° se guarda el Paciente, solo si la Persona se guardó
        if respuesta == 1:
            paciente = Paciente()
            paciente.run = str_run
            paciente.prioridad = str_prioridad.title()
            guardar_paciente(paciente, nuevo=True)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def modificar_objeto_paciente(str_nombre, str_apellido, str_correo, str_telefono, fecha_nacimiento, str_prioridad, paciente: Paciente):
    try:
        persona = paciente.run
        if persona.nombre != str_nombre and str_nombre != '':
            persona.nombre = str_nombre.title()
        if persona.apellido != str_apellido and str_apellido != '':
            persona.apellido = str_apellido.title()
        if persona.correo_electronico != str_correo and str_correo != '':
            persona.correo_electronico = str_correo.lower()
        if persona.telefono != str_telefono and str_telefono != '':
            persona.telefono = str_telefono
        if persona.fecha_nacimiento != fecha_nacimiento and fecha_nacimiento != '':
            persona.fecha_nacimiento = fecha_nacimiento
        guardar_persona(persona)

        if paciente.prioridad != str_prioridad and str_prioridad != '':
            paciente.prioridad = str_prioridad.title()
            guardar_paciente(paciente)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def deshabilitar_objeto_paciente(paciente: Paciente):
    try:
        persona = paciente.run
        persona.habilitado = False

        guardar_persona(persona)
    except Exception as error:
        print(f'{mensaje_error}{error}')


def paciente_por_run(run):
    try:
        paciente = obtener_paciente_run(run)
        if paciente:
            return paciente
    except Exception as error:
        print(f'{mensaje_error}{error}')
