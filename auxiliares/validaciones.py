import re
from datetime import datetime


def validar_run(run):
    patron_run = r'^\d{1,3}(\.?\d{3})*-[0-9kK]$'
    if re.match(patron_run, run):
        run_limpio = run.replace('.', '').replace('-', '')
        digito_verificador = run_limpio[-1]
        numero_run = run_limpio[:-1]
        run_invertido = numero_run[::-1]

        multiplicador = 2
        suma = 0

        for caracter in run_invertido:
            suma += int(caracter) * multiplicador
            multiplicador += 1
            if multiplicador > 7:
                multiplicador = 2

        resto = suma % 11
        digito_calculado = 11 - resto

        if digito_calculado == 11:
            digito_calculado = '0'
        elif digito_calculado == 10:
            digito_calculado = 'K'
        else:
            digito_calculado = str(digito_calculado)

        if digito_calculado.lower() == digito_verificador.lower():
            mensaje = 'RUN válido\n'
        else:
            mensaje = 'RUN Inválido, ingrese nuevamente...\n'
            run = ''
    else:
        mensaje = 'Formato de RUN Inválido, ingrese nuevamente...\n'
        run = ''
    return run, mensaje


def validar_largo_string(valor, largo):
    if len(valor) > largo:
        mensaje = f'Su dato supera los {largo} caracteres permitidos, ingrese nuevamente...\n'
        valor = ''
    else:
        mensaje = 'Dato correcto\n'
    return valor, mensaje


def validar_correo(correo):
    patron_correo = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(patron_correo, correo):
        mensaje = 'Formato de correo válido\n'
    else:
        mensaje = 'Correo Inválido, ingrese nuevamente...\n'
        correo = ''
    return correo, mensaje


def validar_fecha_nacimiento(fecha_nacimiento):
    patron_fecha_nacimiento = r'^\b(0[1-9]|[12]\d|3[01])[/](0[1-9]|1[0-2])[/](19\d\d|20\d\d)\b$'
    if re.match(patron_fecha_nacimiento, fecha_nacimiento):
        try:
            fecha_nacimiento = datetime.strptime(fecha_nacimiento, '%d/%m/%Y')
            mensaje = 'Formato de fecha correcto\n'
        except ValueError:
            mensaje = 'Fecha Inválida, ingrese nuevamente...\n'
            fecha_nacimiento = ''
    else:
        mensaje = 'Fecha Inválida, ingrese nuevamente...\n'
        fecha_nacimiento = ''

    return fecha_nacimiento, mensaje
