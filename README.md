# 🕵️‍♂️ Suite Autónoma Inspector Gadget (Early Stage)

===========================================================================
 ___ _   _ ____  ____  _____ ____ _____ ___  ____     ____    _    ____   ____ _____ _____ 
|_ _| \ | / ___||  _ \| ____/ ___|_   _/ _ \|  _ \   / ___|  / \  |  _ \ / ___| ____|_   _|
 | ||  \| \___ \| |_) |  _| \___ \ | || | | | |_) | | |  _  / _ \ | |_) | |  _|  _|   | |  
 | || |\  |____) |  __/| |___ ___) || || |_| |  _ <  | |_| |/ ___ \|  _ /| |_| | |___  | |  
|___|_| \_|____/|_|   |_____|____/ |_| \___/|_| \_\  \____/_/   \_\_| \_\\____|_____| |_|  
===========================================================================
     [ AGENTE DE INTELIGENCIA ARTIFICIAL ENFOCADO EN CIBERSEGURIDAD ]

**Inspector Gadget** es un ecosistema modular en fase de desarrollo temprano diseñado para actuar como un **Agente de IA Autónomo** enfocado en Ciberseguridad. El sistema centraliza tareas ofensivas (**Red Team**), defensivas (**Blue Team**), análisis forense y monitoreo de servidores mediante una consola central interactiva.

---

## 🚀 Características Clave

- **Privacidad 100% Local (Zero-Knowledge):** Todo el procesamiento de IA corre en tu máquina con **Ollama** (`qwen2.5-coder:7b`). Tus datos, códigos y reportes jamás tocan servidores externos.
- **Orquestación Híbrida (Windows ↔ MV Linux):** El núcleo del programa corre en Windows (PowerShell) y se comunica mediante túneles seguros **SSH** con Máquinas Virtuales (Kali Linux y CAINE OS) para ejecutar herramientas nativas directamente en su Bash.
- **RAG Pasivo y OSINT:** Rastrea información en la web de forma anónima y lee tus archivos locales para darle superpoderes de contexto a la IA sin levantar alertas en las redes auditadas.
- **Proyecto en Expansión:** Diseñado con una arquitectura modular escalable, ideal para integrar nuevas herramientas y automatizaciones a futuro.

---

## 📂 ¿Cómo está organizado el proyecto? (Módulos)

El sistema divide sus tareas en archivos independientes que se combinan entre sí:
1. **`main.py`:** El panel de control. Es el menú en texto que ves en Windows para manejar todo.
2. **`modulo_conexion_vms.py`:** El puente que abre los canales SSH hacia tus máquinas virtuales usando Python (`paramiko`).
3. **`modulo_ia.py` & `modulo_asistente.py`:** El cerebro. Configuran y entrenan al modelo local de Ollama para que actúe como un experto en seguridad.
4. **`modulo_auditoria.py` (Red Team):** Conecta con Kali Linux para automatizar escaneos de red (Nmap) y preparar scripts tácticos para Metasploit.
5. **`modulo_caine.py` (Blue Team / Forense):** Conecta con CAINE OS para recolectar evidencias digitales bajo la política estricta de **Huella Cero** (sin alterar el sistema comprometido).
6. **`modulo_buscador.py` & `modulo_buscador_ddg.py`:** Buscan datos locales y realizan inteligencia pasiva OSINT en la web para enriquecer las respuestas de la IA.

---

## 🛠️ Guía de Instalación Paso a Paso

Sigue estos pasos para dejar la suite lista para ejecutar en tu computadora:

### Paso 1: Requisitos en Windows (Host)
1. Asegúrate de tener instalado **Python 3.14 o superior** y que esté marcado en el PATH de Windows durante la instalación.
2. Instala **Git** en tu sistema si planeas clonar el repositorio.

### Paso 2: Clonar y preparar el entorno
1. Abre tu terminal (PowerShell o CMD) en la carpeta donde desees el proyecto y clona el repositorio:
```cmd
   git clone [https://github.com/TU_USUARIO/Inspector_Gadget.git](https://github.com/TU_USUARIO/Inspector_Gadget.git)
   cd Inspector_Gadget
   Instala las librerías necesarias de Python ejecutando:
```cmd
pip install -r requirements.txt

### Paso 3: Configurar el cerebro de IA (Ollama)
Descarga e instala Ollama para Windows.

Abre una terminal de Windows e inicializa el modelo que usa la suite:

ollama run qwen2.5-coder:7b

(Mantén esta terminal abierta o asegúrate de que Ollama esté corriendo en segundo plano).

### Paso 4: Configurar tus Máquinas Virtuales (Kali y CAINE)
Para que los módulos de Red y Blue team funcionen, tus laboratorios virtuales deben tener el servicio SSH activo:

Enciende tu entorno Linux y ejecuta en su terminal:

sudo apt update && sudo apt install openssh-server -y
sudo systemctl enable ssh --now

Asegúrate de que las IPs de tus máquinas virtuales sean accesibles desde tu Windows (Host).

Paso 5: Ejecutar la Suite
Con todo lo anterior listo, inicia el panel principal desde tu terminal de Windows:

python main.py

🗺️ Próximas Mejoras (Roadmap de Crecimiento)
Al ser un proyecto naciente, se está trabajando activamente en las siguientes implementaciones:

[ ] Monitoreo con Wazuh SIEM: Integración de un módulo Blue Team para la recolección, alertas y análisis de logs de servidores asistido por IA.

[ ] Cifrado de Credenciales: Implementación de bóvedas seguras locales para no almacenar contraseñas SSH en texto plano.

[ ] Generador de Reportes: Creación automática de informes ejecutivos y técnicos en PDF/Markdown tras las auditorías.

⚠️ Descargo de Responsabilidad (Disclaimer)
Este software ha sido desarrollado estrictamente con fines educativos, de investigación académica y de auditoría de seguridad debidamente autorizada. El uso de estas herramientas contra sistemas o redes sin un consentimiento previo, explicitado y por escrito es completamente ilegal. El desarrollador no se hace responsable por el mal uso o daños causados por este ecosistema.