import socket

def get_network_info():
    hostname = socket.gethostname()

    try:
        connection = socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM
        )
        connection.connect(("8.8.8.8", 80))
        ip_address = connection.getsockname()[0]
        connection.close()
    except OSError:
        ip_address = "Unable to detect"

    try:
        interfaces = socket.if_nameindex()
        interface_names = [name for index, name in interfaces]
    except OSError:
        interface_names = []

    return {
        "Local IP Address": ip_address,
        "Network Interfaces": ", ".join(interface_names)
    }
