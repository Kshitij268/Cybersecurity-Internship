import platform
import socket
import getpass
import uuid

def get_system_info():
    mac = uuid.getnode()
    mac_address = ':'.join(
        f'{(mac >> i) & 0xff:02x}'
        for i in range(40, -1, -8)
    )

    return {
        "Hostname": socket.gethostname(),
        "Username": getpass.getuser(),
        "Operating System": platform.system(),
        "OS Version": platform.version(),
        "Architecture": platform.machine(),
        "Processor": platform.processor(),
        "Python Version": platform.python_version(),
        "MAC Address": mac_address
    }
