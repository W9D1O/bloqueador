import time as t
from datetime import datetime,time
import platform
def define_path():
    if platform.system() == "Windows":
        return "C:\\Windows\\System32\\drivers\\etc\\hosts"
    elif platform.system() == "Linux":
        return "/etc/hosts"

path = define_path();
def concatenar():
    existe = False
# Abrimos archivo2.txt y leemos todas las líneas
    with open(path, "r", encoding="utf-8") as f2:
        lineas_archivo2 = set(linea.strip() for linea in f2)  # usamos set para búsquedas rápidas
# Abrimos archivo1.txt y revisamos línea por línea
    with open("linksBloq", "r", encoding="utf-8") as f1:
        for  linea in (f1):
            linea = linea.strip()  # eliminamos espacios y saltos de línea
            if linea in lineas_archivo2:
                existe = True; 
                break

    if not existe:
        with open(path,"a")as f:
            f2 = open("linksBloq")
            for  line in f2:
                f.writelines(line)
        f2.close()

#La verdad que esta parte es un codigo de mierda, bah funciona
def eliminar_links():
    f1 = open(path)
    vf = False # Una suerte de bandera para las lineas que estan repetidas en los archivos
    aux = f1.readlines();
    with open(path,"w") as orig:
        f2 = open("linksBloq")
        f2 = f2.readlines();
        for l1 in aux:
            for l2 in f2:
                if l1 == l2:
                    vf = True
                    break
            if not vf:
                orig.writelines(l1)
            else:
                vf = False
    pass

def main():
    # Obtengo la hora actual
    # Marco la hora inicialf
    inicio = time(6,0)
    # Marco el fin
    fin = time(19,0)

    # Variable que es útil para que el if se ejecute una sola vez
    vf = False
    # Fin del archivo host
    while True:
        hora = datetime.now().time()
        if(hora >= inicio) and (hora < fin) and (not vf):
            concatenar()
            vf = True
        else:
            if(hora >= fin) and vf:
                eliminar_links()
                vf = False
        t.sleep(0.1) 

if __name__ == "__main__":
    main()
