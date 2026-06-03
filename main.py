

# main.py
import os
import sys
import time
# Importamos tus gadgets de búsqueda, inteligencia artificial y entornos remotos
import modulo_buscador
import modulo_ia
import modulo_asistente
import modulo_kali     # 🐉 ¡Nuevo Módulo para el control de Kali Linux!
import modulo_auditoria # 🛡️ ¡Módulo 5: Auditoría, Parcheo y Defensa táctica!
import modulo_caine     # 🕵️‍♂️ ¡Módulo 6: Entorno Forense Digital y OSINT con CAINE!


def limpiar_pantalla():
    """Limpia la terminal para que el menú siempre se vea ordenado."""
    os.system('cls' if os.name == 'nt' else 'clear')

def bienvenida():
    """Muestra el banner de alta tecnología del proyecto."""
    limpiar_pantalla()
    banner = """
    ===========================================================================
====================================================================================
  [I] [N] [S] [P] [E] [C] [T] [O] [R]     [G] [A] [D] [G] [E] [T]
 ====================================================================================
    ===========================================================================
                   [ SISTEMA OPERATIVO AUTÓNOMO DE CIBERSEGURIDAD ]
    """
    print(banner)
    print(" 🤖 Cargando sistemas centrales...")
    time.sleep(0.5)
    print(" 📂 Verificando gadgets en Python... [OK]")
    print(" 🧠 Conectando con el núcleo local... [OK]")
    print(" 🐉 Inicializando pasarela VirtualBox... [OK]")
    print("\n Presiona ENTER para iniciar el panel de control...")
    input()

def menu_principal():
    """Bucle principal que mantiene el menú escuchando órdenes."""
    while True:
        limpiar_pantalla()
        print("""
    =====================================================================
                               PANEL DE CONTROL GENERAL
    =====================================================================
    
    [1] 🔍 GADGETO-BUSCADOR (Rastreo profundo de archivos y datos ocultos)
    [2] 🧠 INVOCAR INSPECTOR GADGET (Consultar Inteligencia Artificial local)
    [3] 🤖 ASISTENTE VIRTUAL CENTRAL (Orquestador Inteligente de Módulos)
    [4] 🐉 ENTORNO KALI LINUX (Consola Bash Interactiva y Herramientas Sudo)
    [5] 🛡️ AUDITORÍA TÁCTICA Y DEFENSA (Escáner, Plan de Parcheo y Exploit en Pausa)
    [6] 🕵️‍♂️ ENTORNO CAINE FORENSICS (Trazabilidad de Incidentes y Módulo OSINT)
    
    [0] ❌ APAGAR AGENTE (Salir del programa)
    
    =====================================================================
        """)
        
        opcion = input("🕵️‍♂️ Inspector, elija una opción: ")
        
        if opcion == "1":
            buscando = True
            while buscando:
                limpiar_pantalla()
                print("=====================================================================")
                print(" 🔍 MÓDULO 1: GADGETO-BUSCADOR ACTIVADO (RAÍZ DEL SISTEMA)")
                print("=====================================================================\n")
                
                nombre_archivo = input("📁 Ingrese el nombre del archivo o documento a buscar: ")
                print("\n Rastreando en TODO el sistema de archivos... Espere un momento.\n")
                
                ruta_raiz = 'C:\\' if os.name == 'nt' else '/'
                resultados = modulo_buscador.gadget_buscar_archivos(nombre_archivo, ruta_inicial=ruta_raiz)
                
                if resultados:
                    print(f"✅ Se encontraron {len(resultados)} coincidencias en el sistema:")
                    for ruta in resultados:
                        print(f" 📍 {ruta}")
                else:
                    print(f"❌ No se encontró ningún archivo con el nombre '{nombre_archivo}'.")
                
                print("\n=====================================================================")
                decision = input(" 🤔 ¿Desea seguir buscando? Presione [1] o presione [ENTER] para el menú principal: ")
                if decision != "1":
                    buscando = False
            
        elif opcion == "2":
            hablando = True
            while hablando:
                limpiar_pantalla()
                print("=====================================================================")
                print(" 🧠 MÓDULO 2: CONEXIÓN CEREBRAL IA (INSPECTOR GADGET AUTÓNOMO)")
                print("=====================================================================\n")
                print("🤖 [Inspector Gadget]: Mi núcleo local en Windows está activo. ¿Qué deseas consultar hoy?")
                print("---------------------------------------------------------------------\n")
                
                consulta = input("🕵️‍♂️ Ingrese su orden o pregunta: ")
                
                if consulta.strip() == "":
                    print("⚠️ No ingresó ninguna pregunta.")
                    time.sleep(1)
                    continue
                
                print("\n🧠 El Inspector está pensando... Espere un momento.\n")
                respuesta_ia = modulo_ia.consultar_inspector(consulta, modelo_ia="qwen2.5-coder:7b")
                
                print("========================= RESPUESTA DE LA IA =========================")
                print(respuesta_ia)
                print("=====================================================================")
                
                print("\n=====================================================================")
                decision = input(" 🤔 ¿Desea hacer otra consulta a la IA? Presione [1] o [ENTER] para el menú principal: ")
                if decision != "1":
                    hablando = False

        elif opcion == "3":
            asistiendo = True
            while asistiendo:
                limpiar_pantalla()
                print("=====================================================================")
                print(" 🤖 MÓDULO 3: ASISTENTE INTERACTIVO Y ORQUESTADOR CENTRAL")
                print("=====================================================================\n")
                print("🤖 [Asistente]: Listo para tomar el control. Puedo delegar búsquedas,")
                print("                responder dilemas o generar reportes de texto.")
                print("---------------------------------------------------------------------\n")
                
                orden = input("🕵️‍♂️ Orden para el Asistente (o escribe 'salir' para volver): ")
                
                if orden.lower() == "salir":
                    asistiendo = False
                    continue
                    
                if orden.strip() == "":
                    continue
                    
                print("\n🤖 El asistente está trazando la estrategia de ejecución...")
                
                # 📡 INTERCEPTOR DE RED: Validamos si la instrucción requiere recolección OSINT externa
                palabras_web = ["busca", "internet", "web", "investiga", "duckduckgo", "osint", "recolectar", "encuentra"]
                necesita_red = any(p in orden.lower() for p in palabras_web)
                
                if necesita_red:
                    print("🌐 [Orquestador]: Alerta de Red detectada. Conectando con DuckDuckGo pasivo...")
                    
                    # 🚀 Ejecutamos el pipeline de IA con inyección de datos de Internet en tiempo real
                    respuesta = modulo_ia.consultar_con_internet(
                        instruccion=orden,
                        consulta_busqueda=orden,
                        contexto_forense="Entorno: Asistente General de Windows. Operador: elrus. El archivo de salida DEBE generarse de forma obligatoria."
                    )
                    
                    print("\n========================= INFORME DEL AGENTE =========================")
                    print(respuesta)
                    print("=====================================================================")
                    
                    # 💾 VOLCADO FÍSICO AUTOMÁTICO: Exportación al Escritorio
                    try:
                        ruta_txt = modulo_caine.guardar_evidencia_forense("busqueda_asistente_red", respuesta)
                        print(f"\n💾 [Orquestador]: Misión cumplida. Archivo escrito y exportado en:")
                        print(f"📍 {ruta_txt}")
                    except Exception as e:
                        print(f"\n⚠️ No se pudo exportar el archivo de texto automáticamente: {str(e)}")
                
                else:
                    # 🧠 CONSULTA INTERNA: Uso del flujo local tradicional si no se requiere internet
                    print("🧠 [Asistente]: Procesando consulta conceptual local...")
                    respuesta = modulo_asistente.procesar_orden_asistente(orden, modelo_ia="qwen2.5-coder:7b")
                    
                    print("\n========================= INFORME DEL AGENTE =========================")
                    print(respuesta)
                    print("=====================================================================")
                
                input("\nPresione ENTER para continuar la conversación...")
        
        elif opcion == "4":
            # 🐉 Invocamos la consola interactiva de Bash sobre VirtualBox
            limpiar_pantalla()
            modulo_kali.consola_interactiva_kali()
            
        elif opcion == "5":
            # 🛡️ Activamos la auditoría de redes con planes de contramedidas
            limpiar_pantalla()
            print("=====================================================================")
            print(" 🛡️ MÓDULO 5: AUDITORÍA TÁCTICA, REMEDIACIÓN Y DEFENSA ACTIVA")
            print("=====================================================================\n")
            
            ip_target = input("🎯 Ingrese la dirección IP del objetivo autorizado: ")
            
            if ip_target.strip() == "":
                print("⚠️ Dirección IP no válida.")
                time.sleep(1)
                continue
                
            informe_defensivo, archivo_rc = modulo_auditoria.ejecutar_auditoria_completa(ip_target)
            
            print("\n======================= INFORME ESTRATÉGICO DEL AGENTE =======================")
            print(informe_defensivo)
            print("==============================================================================")
            print(f"\n⚙️ [Arsenal Configurado]: El script de recursos se guardó en:")
            print(f"📍 {archivo_rc}")
            print("⚠️ Monitoreo en Pausa: El exploit ha sido estructurado pero NO se ha ejecutado.")
            print("   Se mantendrá congelado hasta recibir órdenes directas en Metasploit.")
            
            input("\nPresione ENTER para regresar al menú principal...")
            
        elif opcion == "6":
            # 🕵️‍♂️ Invocamos el entorno de análisis forense y recolección de evidencia CAINE
            modulo_caine.submenu_caine()
            
        elif opcion == "0":
            limpiar_pantalla()
            print("\n Closing Inspector_Gadget... ¡Sistemas protegidos! 🛡️\n")
            sys.exit()
            
        else:
            print("\n⚠️ Opción no válida. Intente de nuevo.")
            time.sleep(1)

if __name__ == "__main__":
    bienvenida()
    menu_principal()

