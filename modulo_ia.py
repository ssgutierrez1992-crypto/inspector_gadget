

# modulo_ia.py
import ollama
import modulo_buscador_ddg  # Asegúrate de tener el archivo modulo_buscador_ddg.py en tu carpeta

def consultar_inspector(pregunta, modelo_ia="qwen2.5-coder:7b"):
    """
    Entrada: La pregunta o instrucción que escribes en el menú.
    Proceso: Conectarse con Ollama en Windows, inyectar el System Prompt del Inspector
             y procesar el razonamiento del modelo local.
    Salida: La respuesta técnica de la IA en formato de texto.
    """
    # Cliente apuntando directamente a la IP clásica de Windows (IPv4)
    cliente_local = ollama.Client(host='http://127.0.0.1:11434')

    system_prompt = (
        "Eres el Inspector Gadget, un agente autónomo experto en ciberseguridad, "
        "auditoría de redes, comandos de consola (Bash/PowerShell) y automatización en Python. "
        "Responde siempre en español, de forma muy técnica, concisa y directo al grano. "
        "Estás integrado en un software modular y tu deber es guiar al usuario elrus "
        "a gestionar sus gadgets de seguridad."
    )
    
    try:
        respuesta = cliente_local.chat(
            model=modelo_ia,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': pregunta}
            ]
        )
        return respuesta['message']['content']
        
    except Exception as e:
        return (
            f"❌ ERROR DE CONEXIÓN CON EL CEREBRO:\n"
            f"Asegúrate de que la aplicación Ollama esté abierta en tu Windows and que "
            f"hayas descargado el modelo ejecutando 'ollama run {modelo_ia}' en tu terminal.\n"
            f"Detalle técnico: {str(e)}"
        )

def consultar_con_internet(instruccion, consulta_busqueda, contexto_forense="", modelo_ia="qwen2.5-coder:7b"):
    """
    Entrada: La instrucción del menú, el término a buscar en la web y el contexto del entorno (ej. CAINE o Kali).
    Proceso: Ejecuta una consulta anónima en DuckDuckGo, extrae los resultados y se los inyecta 
             estructuradamente a Qwen utilizando el cliente de Ollama.
    Salida: El análisis de la IA enriquecido con datos en tiempo real de Internet.
    """
    # 1. El orquestador va a Internet de forma invisible y extrae el texto plano
    datos_vivos_web = modulo_buscador_ddg.buscar_en_internet(consulta_busqueda)
    
    # 2. Construimos la inyección de datos (Prompt Engineering) optimizada para el Inspector
    prompt_con_contexto = f"""
    INSTRUCCIÓN DEL OPERADOR: "{instruccion}"
    
    [DATOS EN TIEMPO REAL EXTRAÍDOS DE DUCKDUCKGO]:
    ---------------------------------------------------------------------
    {datos_vivos_web}
    ---------------------------------------------------------------------
    
    [CONTEXTO DEL ENTORNO OPERATIVO]:
    {contexto_forense}
    
    INDICACIONES EXCLUSIVAS PARA LA RESPUESTA (REGLAS DE OBLIGATORIO CUMPLIMIENTO):
    - NO generes ni sugieras comandos intermedios como 'curl', 'wget' ni scripts manuales de raspado para que el usuario los ejecute. Tu deber es actuar como el agente que ya procesó los datos.
    - Analiza de forma directa la información real extraída arriba y redacta un informe estructurado, verídico y analítico basado estrictamente en esos resultados de fuentes abiertas (OSINT).
    - Filtra y purga de manera drástica la publicidad, metadatos rotos, códigos de error HTTP o texto irrelevante de la captura web.
    - Si la búsqueda web no arroja coincidencias explícitas sobre el objetivo, infórmalo de manera clara y directa sin inventar ni alucinar perfiles falsos.
    - Si el entorno operativo involucra a CAINE, incluye obligatoriamente un recordatorio riguroso sobre la POLÍTICA DE HUELLA CERO (Bloqueo y eliminación estricta de cookies de seguimiento, navegación efímera en incógnito y no dejar sesiones abiertas en navegadores).
    """
    
    # 3. Reutilizamos la función nativa que ya creaste para procesar el paquete completo
    return consultar_inspector(pregunta=prompt_con_contexto, modelo_ia=modelo_ia)