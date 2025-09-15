from functions.os_ops import paths, alias_apps
import os
import subprocess as sp
def abrir_aplicacion_por_comando(comando):
    comando = comando.lower()

    for app, alias_list in alias_apps.items():
        if any(alias in comando for alias in alias_list):
            ruta = paths.get(app)
            if ruta:
                try:
                    if "--" in ruta:
                        sp.Popen(ruta, shell=True)
                    else:
                        os.startfile(ruta)
                    return f"Abriendo {app}"
                except Exception as e:
                    return f"No pude abrir {app}. Error: {e}"
    return "No encontré la aplicación que mencionaste."
