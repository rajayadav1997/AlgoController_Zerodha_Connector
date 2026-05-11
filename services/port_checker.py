# here is the port checker code
# import socket

# def check_port(host,port):
#     sockt=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
#     sockt.settimeout(1)
#     result=sockt.connect_ex((host,port))
#     sockt.close()
#     return result== 0


import socket

def find_running_port(host, ports):
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((host, port))
            sock.close()

            if result == 0:
                return port
        except:
            pass
    return None