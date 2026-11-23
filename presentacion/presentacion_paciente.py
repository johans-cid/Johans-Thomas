from prettytable import PrettyTable

from auxiliares import mensaje_error
import negocio as neg
from auxiliares import (
    validar_run,
    validar_largo_string,
    validar_correo,
    validar_fecha_nacimiento)


def solicitar_run(str_input, opcional=False):
    run = ''
    while run == '':
        run = input(str_input).strip()
        if opcional and run == '':
            return ''
        run, mensaje = validar_run(run)
        print(mensaje)
        if run != '':
            return run


def solicitar_dato_obligatorio(str_input, largo=50):
    while True:
        valor = input(str_input).strip()
        valor, mensaje = validar_largo_string(valor, largo)
        print(mensaje)
        if valor != '':
            return valor


def solicitar_dato_opcional(str_input, largo=50, opcional=False):
    while True:
        valor = input(str_input).strip()
        if opcional and valor == '':
            return ''
        valor, mensaje = validar_largo_string(valor, largo)
        print(mensaje)
        if valor:
            return valor


def solicitar_correo(str_input, opcional=False):
    while True:
        correo = input(str_input).strip()
        if opcional and correo == '':
            return ''
        correo, mensaje = validar_correo(correo)
        print(mensaje)
        if correo:
            return correo


def solicitar_fecha_nacimiento(str_input, opcional=False):
    while True:
        fecha_nacimiento = input(str_input).strip()
        if opcional and fecha_nacimiento == '':
            return ''
        fecha_nacimiento, mensaje = validar_fecha_nacimiento(fecha_nacimiento)
        print(mensaje)
        if fecha_nacimiento:
            return fecha_nacimiento


def mostrar_listado_pacientes():
    try:
        tabla_pacientes = PrettyTable()
        tabla_pacientes = neg.procesar_listado_pacientes(tabla_pacientes)
        if tabla_pacientes:
            print(tabla_pacientes)
        else:
            print('No hay pacientes registrados.\n')
    except Exception as error:
        print(f'{mensaje_error}{error}')


def crear_paciente():
    titulo = '\nIngrese los datos del Paciente'
    print(titulo)
    print('=' * len(titulo))

    run = solicitar_run('RUN (11.111.111-1): ')
    nombre = solicitar_dato_obligatorio('Nombre: ')
    apellido = solicitar_dato_obligatorio('Apellido: ')
    correo = solicitar_correo('Correo: ')
    telefono = solicitar_dato_opcional('Teléfono (ENTER para omitir): ', largo=20, opcional=True)
    fecha_nacimiento = solicitar_fecha_nacimiento(
        'Fecha de Nacimiento [dd/mm/aaaa]: ')
    prioridad = solicitar_dato_obligatorio('Prioridad: ', largo=20)

    neg.crear_objeto_paciente(
        run, nombre, apellido, correo, telefono, fecha_nacimiento, prioridad)


def modificar_paciente():
    titulo = '\nIngrese los datos del Paciente a modificar'
    print(titulo)
    print('=' * len(titulo))

    run = solicitar_run('RUN (11.111.111-1): ')
    paciente = neg.paciente_por_run(run)
    if not paciente:
        print('Paciente no encontrado.')
        return

    # El RUN no se modifica porque es la llave primaria de persona y paciente
    nombre = solicitar_dato_opcional(
        'Nombre (ENTER para conservar): ', opcional=True)
    apellido = solicitar_dato_opcional(
        'Apellido (ENTER para conservar): ', opcional=True)
    correo = solicitar_correo(
        'Correo (ENTER para conservar): ', opcional=True)
    telefono = solicitar_dato_opcional(
        'Teléfono (ENTER para conservar): ', largo=20, opcional=True)
    fecha_nacimiento = solicitar_fecha_nacimiento(
        'Fecha de Nacimiento [dd/mm/aaaa] (ENTER para conservar): ',
        opcional=True)
    prioridad = solicitar_dato_opcional(
        'Prioridad (ENTER para conservar): ', largo=20, opcional=True)

    neg.modificar_objeto_paciente(
        nombre, apellido, correo, telefono, fecha_nacimiento, prioridad, paciente
    )


def eliminar_paciente():
    titulo = '\nIngrese los datos del Paciente a eliminar'
    print(titulo)
    print('=' * len(titulo))

    run = solicitar_run('RUN (11.111.111-1): ')
    paciente = neg.paciente_por_run(run)
    if not paciente:
        print('Paciente no encontrado.')
        return
    else:
        persona = paciente.run
        print(f'¿Está seguro de ELIMINAR al paciente {persona.run} {persona.apellido}, {persona.nombre}?')
        opcion = input('Ingrese S/N:')
        if opcion.lower() == 's':
            neg.deshabilitar_objeto_paciente(paciente)
        else:
            return
