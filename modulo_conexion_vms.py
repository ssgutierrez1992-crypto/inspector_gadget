

import subprocess
import time
import paramiko

# CONFIGURACIÓN DEL ENTORNO FORENSE
# Asegúrate de que el nombre coincida EXACTAMENTE con el que sale en tu VirtualBox
CAINE_VM_NAME = "CAINE_Forense" 

# Datos de acceso SSH por defecto de tu máquina CAINE
CAINE_IP = "127.0.0.1"  # Usamos localhost asumiendo reenvío de puertos (Port Forwarding)
CAINE_PORT = 2222       # Puerto configurado en VirtualBox para SSH (por ejemplo, 2222 -> 22)
CAINE_USER = "caine"    # Usuario del sistema CAINE
CAINE_PASS = "caine"    # Contraseña del sistema CAINE (o root según tu configuración)

def asegurar_caine_activa():
    """Verifica el estado de CAINE en VirtualBox. Si está cerrada, la inicia en segundo plano."""
    vbox_path = r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
    
    if not os.path.exists(vbox_path):
        print("⚠️ No se encontró VBoxManage.exe en la ruta por defecto de Oracle.")
        return False

    print(f"🤖 [VirtualBox]: Verificando estado de la máquina '{CAINE_VM_NAME}'...")
    
    # Comprobamos si ya está corriendo
    cmd_status = f'"{vbox_path}" list runningvms'
    resultado = subprocess.run(cmd_status, shell=True, capture_output=True, text=True)
    
    if CAINE_VM_NAME not in resultado.stdout:
        print(f"🔌 [CAINE OS] Se encuentra apagada. Levantando servicios forenses en segundo plano...")
        # Levantamos la VM en modo headless (oculto) para no interrumpir tu pantalla de Windows
        cmd_start = f'"{vbox_path}" startvm "{CAINE_VM_NAME}" --type headless'
        subprocess.run(cmd_start, shell=True, capture_output=True)
        
        print("⏳ Esperando a que el kernel de CAINE inicie y configure la red (15 segundos)...")
        time.sleep(15)
        print("🚀 [CAINE OS] Servidor en línea y listo para recibir instrucciones.")
    else:
        print("✅ [CAINE OS] La máquina virtual ya se encuentra activa y en ejecución.")
    return True

def ejecutar_comando_en_bash_caine(comando_bash):
    """
    Se conecta mediante SSH al Bash de CAINE, ejecuta la orden solicitada por 
    el operador o la IA, y devuelve la telemetría del sistema en formato de texto.
    """
    # Nos aseguramos primero de que el motor de la máquina esté encendido
    if not asegurar_caine_activa():
        return "❌ Error crítico: No se pudo verificar o encender la infraestructura de CAINE."
    
    print(f"📡 [SSH] Conectando a la terminal de CAINE para ejecutar: '{comando_bash}'...")
    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        # Establecemos el puente SSH hacia el Linux de CAINE
        ssh_client.connect(hostname=CAINE_IP, port=CAINE_PORT, username=CAINE_USER, password=CAINE_PASS, timeout=10)
        
        # Inyectamos el comando directamente en el Bash de la máquina virtual
        stdin, stdout, stderr = ssh_client.exec_command(comando_bash)
        
        salida = stdout.read().decode('utf-8')
        errores = stderr.read().decode('utf-8')
        
        ssh_client.close()
        
        if errores and not salida:
            return f"⚠️ Bash de CAINE reportó una advertencia/error:\n{errores}"
            
        return salida if salida else "[OK] Comando ejecutado con éxito (Sin salida de texto)."
        
    except Exception as e:
        return f"❌ Fallo en la conexión SSH con CAINE: {str(e)}\nRevisa las configuraciones de red de tu VirtualBox."