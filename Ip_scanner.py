import subprocess
import sys
import platform
from concurrent.futures import ThreadPoolExecutor

# Verifica se o argumento foi passado
if len(sys.argv) != 2:
    print("Uso: python Ip_scanner.py <IP_base>")
    sys.exit(1)

userIP = sys.argv[1]
param = "-n" if platform.system().lower() == "windows" else "-c"

def ping(ip):
    try:
        subprocess.check_output(["ping", param, "1", ip], stderr=subprocess.STDOUT, universal_newlines=True)
        return f"{ip} está ativo"
    except subprocess.CalledProcessError:
        return f"{ip} não está ativo"

# Executa em paralelo para mais velocidade
with ThreadPoolExecutor(max_workers=50) as executor:
    for result in executor.map(ping, [f"{userIP}.{i}" for i in range(1, 256)]):
        print(result)
