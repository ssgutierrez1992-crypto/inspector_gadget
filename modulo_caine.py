

import os
import time
import warnings

# Silenciamos advertencias de paquetes antiguos o renombrados en la terminal
warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=UserWarning)

import modulo_conexion_vms  # 🔌 Enlace SSH real con el Bash de CAINE
import modulo_ia
import modulo_buscador_ddg  # 📸 Extractor y descargador de imágenes
from duckduckgo_search import DDGS  # Motor unificado

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def obtener_ruta_salida():
    """
    Localiza dinámicamente el Escritorio del usuario actual y garantiza
    que la carpeta 'inspector gadget' exista.
    """
    perfil_usuario = os.environ.get("USERPROFILE") or os.path.expanduser("~")
    ruta_escritorio = os.path.join(perfil_usuario, "Desktop", "inspector gadget")
    
    if not os.path.exists(ruta_escritorio):
        os.makedirs(ruta_escritorio)
        
    return ruta_escritorio

def guardar_evidencia_forense(nombre_base, contenido):
    """
    Escribe los datos recolectados en un archivo de texto plano
    dentro de la carpeta en el Escritorio.
    """
    carpeta_destino = obtener_ruta_salida()
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"{nombre_base}_{timestamp}.txt"
    ruta_final = os.path.join(carpeta_destino, nombre_archivo)
    
    with open(ruta_final, "w", encoding="utf-8") as f:
        f.write(contenido)
        
    return ruta_final

def buscar_en_duckduckgo(consulta, max_resultados=3):
    """
    Realiza una búsqueda privada y sin rastreo en DuckDuckGo para 
    recolectar fuentes vivas usando la sintaxis unificada.
    """
    print(f"🔍 [DuckDuckGo]: Realizando consulta encubierta para: '{consulta}'...")
    try:
        with DDGS() as ddgs:
            busqueda = ddgs.text(consulta, max_results=max_resultados)
            resultados = [r for r in busqueda] if busqueda else []
            
            if not resultados:
                return "No se encontraron fuentes públicas indexadas en la red para este objetivo."
            
            contexto_busqueda = ""
            for i, res in enumerate(resultados, 1):
                titulo = res.get('title', 'Sin título')
                link = res.get('href', 'Sin enlace')
                cuerpo = res.get('body', 'Sin contenido')
                contexto_busqueda += f"📄 Fuente [{i}]: {titulo}\n🔗 Enlace: {link}\n📝 Fragmento: {cuerpo}\n\n"
            return contexto_busqueda
    except Exception as e:
        return f"⚠️ No se pudo obtener información en tiempo real debido a un fallo de conexión: {str(e)}"

def mostrar_alerta_cookies():
    """
    Despliega la advertencia obligatoria de huella cero en entornos forenses.
    """
    print("="*75)
    print(" 🛑 ALERTA DE PROTOCOLO FORENSE: POLÍTICA DE HUELLA CERO (ANTI-COOKIES)")
    print("="*75)
    print(" 🔒 [CAINE Environment]: Toda recolección pasiva exige mitigar el rastreo.")
    print(" ⚠️  REGLAS OPERATIVAS ANTES DE CONTINUAR:")
    print("    1. Si abres enlaces o usas el navegador, activa estrictamente el MODO INCÓGNITO.")
    print("    2. Bloquea o elimina las Cookies de terceros para evitar rastreos inversos.")
    print("    3. NO inicies sesión en ninguna cuenta personal durante esta auditoría.")
    print("="*75 + "\n")
    time.sleep(1.2)


def submenu_caine():
    while True:
        limpiar_pantalla()
        print("""
    =====================================================================
          🕵️‍♂️ MÓDULO 6: ENTORNO FORENSE DIGITAL & OSINT (CAINE OS)
    =====================================================================
    
    [1] 🚨 RASTREO DE ATACANTES Y TRAZABILIDAD (Conexión real Bash CAINE)
    [2] 🌐 INVESTIGACIÓN OSINT CON DUCKDUCKGO (Fusión IA + Descarga Fotos)
    
    [0] ↩️ VOLVER AL PANEL GENERAL
    =====================================================================
        """)
        
        opcion = input("🕵️‍♂️ Elija una opción de investigación: ")
        
        if opcion == "1":
            limpiar_pantalla()
            print("=====================================================================")
            print(" 🚨 RAMA 1: TRAZABILIDAD DE INCIDENTES Y LOGS DE RED REALES (CAINE)")
            print("=====================================================================\n")
            print("Seleccione la acción forense a ejecutar de forma real en CAINE:")
            print("[A] Analizar sockets de red activos y conexiones sospechosas (ss -tulnp)")
            print("[B] Volcar tabla de enrutamiento y vecinos ARP actuales (arp -a)")
            print("[0] Volver")
            
            accion = input("\n🕵️‍♂️ Selección: ").upper()
            if accion in ["A", "B"]:
                comando_real = "ss -tulnp" if accion == "A" else "arp -a"
                nombre_doc = "evidencia_red_real" if accion == "A" else "evidencia_arp_real"
                
                print("\n📡 Invocando al puente SSH para interactuar con el Bash de CAINE...")
                
                # 🚀 EXECUCIÓN REAL EN LA VM
                resultado_bash = modulo_conexion_vms.ejecutar_comando_en_bash_caine(comando_real)
                
                print("\n========================= SALIDA DIRECTA DE CAINE =========================")
                print(resultado_bash)
                print("===========================================================================")
                
                # Guardamos la telemetría real del sistema de CAINE en el escritorio de Windows
                ruta_guardado = guardar_evidencia_forense(nombre_doc, resultado_bash)
                print(f"\n✅ Evidencia real extraída y almacenada con éxito en:")
                print(f"📍 {ruta_guardado}")
            
            input("\nPresione ENTER para continuar...")
            
        elif opcion == "2":
            limpiar_pantalla()
            print("=====================================================================")
            print(" 🌐 RAMA 2: INTELIGENCIA DE FUENTES ABIERTAS (OSINT - DDG + QWEN)")
            print("=====================================================================\n")
            
            mostrar_alerta_cookies()
            
            datos_busqueda = input("📝 Ingrese las pistas del objetivo (Nombre, Alias, Foto o Empresa): ")
            
            if datos_busqueda.strip() == "":
                print("⚠️ Entrada vacía.")
                time.sleep(1)
                continue
            
            # Ejecutamos la búsqueda en vivo en DuckDuckGo antes de llamar a la IA
            fuentes_reales = buscar_en_duckduckgo(datos_busqueda, max_resultados=4)
                
            print("\n🧠 Procesando perfiles de inteligencia y metadatos pasivos con Qwen...")
            
            prompt_osint = (
                f"Actúas como un Investigador Forense Digital de CAINE y Especialista en Inteligencia OSINT.\n"
                f"El operador está investigando el siguiente objetivo: '{datos_busqueda}'.\n\n"
                f"A continuación se te proporcionan los resultados REALES obtenidos en vivo "
                f"desde el motor de búsqueda privado DuckDuckGo sobre este objetivo:\n"
                f"---------------------------------------------------------------------\n"
                f"{fuentes_reales}\n"
                f"---------------------------------------------------------------------\n\n"
                f"Analiza minuciosamente el contexto anterior y genera un 'Informe de Reconocimiento de Huella Digital'.\n"
                f"Estructura tu respuesta detalladamente bajo estos tres puntos principales:\n"
                f"1. EVALUACIÓN DE PISTAS: Qué información relevante e hilos de investigación se extraen de este input.\n"
                f"2. HALLAZGOS EN LA RED Y HOJA DE RUTA: Sintetiza lo encontrado en los resultados de DuckDuckGo anteriores y "
                f"detalla qué pasos o herramientas de CAINE (como exiftool, sherlock, o mounter) se deben correr para verificarlo.\n"
                f"3. MEDIDAS DE CONTRA-INTELIGENCIA: Pasos estrictos para asegurar el anonimato del operador, remarcando la "
                f"prohibición absoluta de guardar cookies o credenciales en el navegador durante el análisis de este caso."
            )
            
            # Consultamos al modelo local inyectándole el contexto real de Internet
            informe_osint = modulo_ia.consultar_inspector(prompt_osint, modelo_ia="qwen2.5-coder:7b")
            
            print("\n========================= RECONOCIMIENTO OSINT =========================")
            print(informe_osint)
            print("=========================================================================")
            
            # Volcado automático al archivo de texto en la carpeta del escritorio
            ruta_carpeta_general = obtener_ruta_salida()
            ruta_guardado = guardar_evidencia_forense("reporte_osint_ddg", informe_osint)
            print(f"\n💾 [Inteligencia]: Archivo de caso generado y exportado en:")
            print(f"📍 {ruta_guardado}")
            
            # 📸 EXTRACTOR BINARIO: Intenta descargar imágenes asociadas de forma totalmente oculta
            print("\n📸 [Extractor]: Buscando evidencias visuales (rostros/perfiles) en la red...")
            modulo_buscador_ddg.descargar_fotos_objetivo(datos_busqueda, ruta_carpeta_general, max_fotos=3)
            
            input("\nPresione ENTER para regresar al submenú de CAINE...")
            
        elif opcion == "0":
            break
        else:
            print("⚠️ Opción no válida.")
            time.sleep(1)