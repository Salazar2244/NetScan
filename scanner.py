import socket

def scan_port(host,port):
    try:   
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM) # Démarre un serveur, AF_INET = IPV4, SOCK_STREAM = TCP
        s.settimeout(1) # On limite le temps d'attente à une seconde
        result = s.connect_ex((host,port)) # On tente de se connecter
        s.close()

        if result == 0:
            print(f"Le port {port} est ouvert")
        else:
            print(f"Le port {port} est fermé")
    except Exception as e:
        print("Erreur : ",e)
if __name__ == "__main__":
    scan_port("127.0.0.1", 8000)
