import socket
import tqdm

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



def scan_ports(host):
    try:
        for port in tqdm.tqdm(range(1024),colour='green', desc='Scan en cours...' ): # On scan tous les ports importants de la machine
            scan_port(host,port)
    except Exception as e:
        print("Erreur :",e)

if __name__ == "__main__":
    scan_ports("127.0.0.1")