

# modulo_asistente.py
import os
import json
import pandas as pd
import subprocess  # 💥 Librería nativa para interactuar con Windows
import modulo_buscador
import modulo_ia
import modulo_kali  # 🐉 ¡CONEXIÓN ESTABLECIDA CON EL MÓDULO DE KALI!

# 📄 Archivo permanente para que el Inspector mantenga el hilo de la conversación
ARCHIVO_MEMORIA = "memoria_asistente.json"

def obtener_ruta_escritorio():
    """Detecta automáticamente la ruta del Escritorio de Windows del usuario."""
    return os.path.join(os.environ['USERPROFILE'], 'Desktop')

def leer_contenido_archivo(ruta_archivo):
    """Detecta el tipo de archivo y extrae su contenido en texto limpio."""
    ext = os.path.splitext(ruta_archivo)[1].lower()
    if ext == '.xlsx' or ext == '.xls':
        df = pd.read_excel(ruta_archivo)
        return f"Contenido del archivo Excel:\n{df.to_string()}"
    elif ext in ['.py', '.txt', '.json', '.html', '.css']:
        with open(ruta_archivo, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    else:
        return f"[Archivo no soportado directamente, enviando metadatos]: Nombre: {os.path.basename(ruta_archivo)}"


# --- 🧠 FUNCIONES DE GESTIÓN DE MEMORIA ADAPTADAS A TU MODULO_IA ---
def cargar_historial_con_reglas():
    """Carga la memoria del JSON. Si no existe, inyecta las reglas de personalidad y tamaño."""
    if not os.path.exists(ARCHIVO_MEMORIA):
        # 📏 Aquí controlamos que las respuestas sean equilibradas y precisas
        reglas_agente = {
            "role": "system",
            "content": (
                "Actúas como el Inspector Gadget. Tus respuestas deben ser equilibradas: "
                "ni tan largas (máximo 2 o 3 párrafos cortos) ni tan cortas (aporta valor técnico). "
                "Mantén un tono de agente analítico. Evita dar tutoriales de muchos pasos "
                "a menos que el usuario te lo pida explícitamente."
            )
        }
        return [reglas_agente]
    
    with open(ARCHIVO_MEMORIA, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_historial(historial):
    """Guarda los diálogos en el JSON para que el agente recuerde en la próxima ejecución."""
    with open(ARCHIVO_MEMORIA, "w", encoding="utf-8") as f:
        json.dump(historial, f, indent=4, ensure_ascii=False)

def consultar_ia_con_memoria(nuevo_mensaje, historial, modelo_ia):
    """Encapsula la memoria convirtiendo todo el historial a un String plano compatible."""
    # 1. Guardamos la nueva pregunta del usuario en el historial interno (JSON)
    historial.append({"role": "user", "content": nuevo_mensaje})
    
    # 2. Convertimos TODO el historial acumulado en un único String plano.
    texto_plano_contexto = ""
    for msg in historial:
        if msg["role"] == "system":
            texto_plano_contexto += f"Instrucciones del Sistema: {msg['content']}\n\n"
        elif msg["role"] == "user":
            texto_plano_contexto += f"Usuario: {msg['content']}\n"
        elif msg["role"] == "assistant":
            texto_plano_contexto += f"Inspector: {msg['content']}\n"
            
    texto_plano_contexto += "\nInspector, responde al último mensaje del Usuario basándote en las instrucciones y la conversación previa."

    # 3. Le pasamos el string limpio a tu modulo_ia original
    respuesta_ia = modulo_ia.consultar_inspector(texto_plano_contexto, modelo_ia)

    # 4. Guardamos la respuesta del Inspector en el historial para que no la olvide
    historial.append({"role": "assistant", "content": respuesta_ia})
    guardar_historial(historial)
    
    return respuesta_ia
# ------------------------------------------------------------------


def procesar_orden_asistente(orden, modelo_ia="qwen2.5-coder:7b"):
    """
    Módulo 3 super mejorado: Con memoria contextual persistente (JSON),
    capacidad de abrir carpetas operativas, análisis inteligente de archivos
    y ejecución automatizada de auditorías/comandos en Kali Linux.
    """
    # Cargamos la memoria del chat antes de empezar
    historial = cargar_historial_con_reglas()

    # 🚀 INTERCEPTOR DE SISTEMA NATIVO (Se ejecuta antes de llamar a la IA)
    if "abrir" in orden.lower() and "carpeta" in orden.lower():
        palabras = orden.lower().split()
        try:
            idx = palabras.index("carpeta")
            # Tomamos la palabra que está justo después de "carpeta" y limpiamos signos
            nombre_carpeta = palabras[idx + 1].replace("?", "").replace("¿", "").strip()
        except (ValueError, IndexError):
            nombre_carpeta = ""

        if nombre_carpeta:
            ruta_escritorio = obtener_ruta_escritorio()
            ruta_carpeta_real = os.path.join(ruta_escritorio, nombre_carpeta)
            
            # Verificamos si la carpeta realmente existe en el Escritorio
            if os.path.exists(ruta_carpeta_real) and os.path.isdir(ruta_carpeta_real):
                print(f"\n📂 [Asistente]: Localizada la carpeta '{nombre_carpeta}'. Invocando explorador...")
                subprocess.Popen(f'explorer "{ruta_carpeta_real}"')
                return f"✅ ¡Misión cumplida! He ejecutado el comando de sistema. La carpeta '{nombre_carpeta}' ya debe estar abierta en tu pantalla."
            else:
                return f"❌ Detecté tu intención de abrir la carpeta '{nombre_carpeta}', pero no la encontré en tu Escritorio.\n📍 Ruta buscada: {ruta_carpeta_real}"

    # --- DESPACHADOR CONCEPTUAL / DE ARCHIVOS / DE KALI ---
    # 🧠 Modificamos el mapa mental de Qwen para que entienda comandos de Linux/Kali
    prompt_decision = (
        f"Eres el despachador del Inspector Gadget. Analiza la orden del usuario: '{orden}'\n"
        f"Debes identificar qué acción requiere el usuario de forma estricta.\n"
        f"Responde ESTRICTAMENTE en formato JSON plano con esta estructura:\n"
        f"{{\n"
        f"  \"requiere_analisis_archivo\": true o false,\n"
        f"  \"nombre_archivo_a_buscar\": \"nombre del archivo mencionado con su extension o vacio\",\n"
        f"  \"ejecutar_en_kali\": true o false (Pon true si pide usar nmap, airmon, ifconfig, o comandos de ciberseguridad en la VM),\n"
        f"  \"comando_kali_sugerido\": \"El comando exacto de Linux a ejecutar en Bash si ejecutar_en_kali es true, sino vacio\",\n"
        f"  \"pregunta_ia\": \"Instrucción detallada de qué analizar o la pregunta general\"\n"
        f"}}"
    )
    
    try:
        # 1. La IA analiza la intención de la orden actual
        decision_raw = modulo_ia.consultar_inspector(prompt_decision, modelo_ia)
        decision_clean = decision_raw.replace("```json", "").replace("```", "").strip()
        datos = json.loads(decision_clean)
        
        # 2. CASO ARCHIVO: Si detecta que quieres analizar un documento de tu PC
        if datos.get("requiere_analisis_archivo"):
            target_file = datos.get("nombre_archivo_a_buscar")
            print(f"\n🔍 [Asistente]: Detecté que deseas analizar el archivo '{target_file}'. Buscándolo en el sistema...")
            
            ruta_raiz = 'C:\\' if os.name == 'nt' else '/'
            coincidencias = modulo_buscador.gadget_buscar_archivos(target_file, ruta_inicial=ruta_raiz)
            
            if not coincidencias:
                return f"❌ No pude encontrar el archivo '{target_file}' en tu PC para analizarlo."
                
            ruta_real = coincidencias[0]
            print(f"📖 [Asistente]: Archivo localizado en: {ruta_real}. Leyendo datos...")
            contenido_interno = leer_contenido_archivo(ruta_real)
            
            # Construimos la instrucción inyectando los datos del archivo
            mensaje_archivo = (
                f"Analiza este archivo basándote en mi solicitud: {datos.get('pregunta_ia')}\n\n"
                f"--- INICIO DEL CONTENIDO ---\n{contenido_interno}\n--- FIN DEL CONTENIDO ---"
            )
            
            print("🧠 [Asistente]: Procesando los datos del archivo con memoria contextual...")
            conclusion_ia = consultar_ia_con_memoria(mensaje_archivo, historial, modelo_ia)
            
            # Guardamos el reporte en el Escritorio
            ruta_escritorio = obtener_ruta_escritorio()
            ruta_final_txt = os.path.join(ruta_escritorio, "conclucion.txt")
            with open(ruta_final_txt, "w", encoding="utf-8") as f:
                f.write(conclusion_ia)
                
            return (f"💾 [Asistente]: ¡Misión cumplida!\n"
                    f"He analizado el archivo '{target_file}' y guardé el informe en tu Escritorio:\n"
                    f"📍 {ruta_final_txt}")
        
        # 🐉 CASO KALI AUTOMÁTICO: Si la IA decide que la orden debe ejecutarse en la máquina virtual
        elif datos.get("ejecutar_en_kali"):
            comando_bash = datos.get("comando_kali_sugerido")
            print(f"\n🐉 [Asistente]: Detecté requerimiento táctico en Kali. Comando asignado: '{comando_bash}'")
            
            # Aseguramos de manera transparente que la máquina virtual esté encendida
            modulo_kali.verificar_y_encender_vm()
            
            print("⚙️ Enviando flujo al Bash de VirtualBox en segundo plano...")
            # Ejecutamos con sudo a través de la pasarela que construimos
            salida_terminal = modulo_kali.ejecutar_en_vbox(comando_bash, como_sudo=True)
            
            print("🧠 [Asistente]: Interpretando métricas e informe de la consola con Qwen...")
            # Inyectamos los resultados de Kali en la memoria del agente de IA
            prompt_analisis = (
                f"El usuario te pidió la orden: '{orden}'.\n"
                f"Ejecutaste en la consola de Kali Linux el comando `{comando_bash}` y el sistema arrojó la siguiente respuesta:\n"
                f"-----\n{salida_terminal}\n-----\n"
                f"Como el Inspector Gadget, traduce y analiza técnicamente lo que sucedió para el usuario."
            )
            return consultar_ia_con_memoria(prompt_analisis, historial, modelo_ia)

        # 3. CASO CONCEPTUAL: Si es una pregunta de chat común
        else:
            print("\n🧠 [Asistente]: Procesando consulta conceptual con memoria integrada...")
            return consultar_ia_con_memoria(datos.get("pregunta_ia"), historial, modelo_ia)
            
    except Exception as e:
        print("\n⚠️ [Asistente]: Desajuste en el flujo. Ejecutando modo de respaldo con memoria...")
        return consultar_ia_con_memoria(orden, historial, modelo_ia)