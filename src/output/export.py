import pandas as pd


def build_dataframe(data):
    vacante = data["vacante"]
    postulados = data["postulados"]
    puntajes = data["puntajes"]

    filas = []

    for i in range(len(postulados)):
        postulado = postulados[i]

        fila = {
            # Datos de la vacante (se repiten)
            "ID_VACANTE": vacante.get("id_vacante"),
            "AREA": vacante.get("area"),
            "MUNICIPIO": vacante.get("municipio"),
            "ESTABLECIMIENTO": vacante.get("establecimiento"),
            "SEDE": vacante.get("sede"),

            # Datos del postulado
            "IDENTIFICACION": postulado.get("cedula"),
            "NOMBRE": postulado.get("nombre"),
            "APELLIDO": postulado.get("apellido"),
            "PUNTAJE": puntajes[i] if i < len(puntajes) else None,
            "LUGAR_NACIMIENTO": postulado.get("lugar_nacimiento"),
            "LUGAR_RESIDENCIA": postulado.get("lugar_residencia"),
            "DIRECCION": postulado.get("direccion"),
            "CELULAR": postulado.get("celular"),
            "CELULAR2": postulado.get("celular2"),
            "CORREO_ELECTRONICO": postulado.get("correo"),
            "CORREO_ELECTRONICO2": postulado.get("correo2"),
        }

        filas.append(fila)

    df = pd.DataFrame(filas)


    return df


def export_to_excel(data, filename="resultado.xlsx"):
    df = build_dataframe(data)

    import pandas as pd
    fullName = df.NOMBRE + " " + df.APELLIDO
    df.insert(6, 'NOMBRE_COMPLETO', fullName, allow_duplicates=False)
    del df['NOMBRE']
    del df['APELLIDO']
    df['AREA'] = df['AREA'].str.upper()
    df['MUNICIPIO'] = df['MUNICIPIO'].str.upper()
    df['NOMBRE_COMPLETO'] = df['NOMBRE_COMPLETO'].str.upper()
    df['NOMBRE_COMPLETO'] = df['NOMBRE_COMPLETO'].replace({'Á':'A','À':'A','á':'A','à':'A','É':'E','È':'E','é':'E','è':'E','Í':'I','Ì':'I','í':'I','ì':'I','Ó':'O','Ò':'O','ó':'O','ò':'O','Ú':'U','Ù':'U','ú':'U','ù':'U','ü':'U','Ü':'U'}, regex=True)

    df.to_excel(filename, index=False)

    print(f"✅ Excel generado: {filename}")