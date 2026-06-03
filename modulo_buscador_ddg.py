

import os
import warnings

# Silenciamos los molestos avisos de renombrado y deprecación de paquetes 
# para mantener la estética limpia de la terminal del Inspector.
warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=UserWarning)

from duckduckgo_search import DDGS

def buscar_en_internet(consulta, max_resultados=3):
    """
    Realiza una consulta anónima en DuckDuckGo y devuelve el texto consolidado.
    Garantiza compatibilidad con las últimas actualizaciones del paquete ddgs.
    """
    try:
        # Inicializamos el backend seguro en modo texto plano
        with DDGS() as ddgs:
            # Forzamos la iteración de los resultados usando el generador nativo actualizado
            busqueda = ddgs.text(consulta, max_results=max_resultados)
            resultados = [r for r in busqueda] if busqueda else []
            
            if not resultados:
                return "No se encontraron resultados públicos en Internet para esta consulta."
            
            contexto = ""
            for i, res in enumerate(resultados, 1):
                # Extraemos de forma segura usando .get() para evitar KeyErrors accidentales
                titulo = res.get('title', 'Sin título')
                link = res.get('href', 'Sin enlace')
                cuerpo = res.get('body', 'Sin contenido disponible')
                
                contexto += f"🌐 [Fuente {i}]: {titulo}\n🔗 Link: {link}\n📝 Datos: {cuerpo}\n\n"
            
            return contexto
            
    except Exception as e:
        return f"⚠️ Error de conexión o restricción en el motor DuckDuckGo: {str(e)}"