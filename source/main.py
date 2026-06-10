import socket
import os

# This code just sniffs IPv4.
# Listening on all interfaces, this works on any machine without changing the IP

HOST = '0.0.0.0'

def main():
    # Determine the HOST OS & assign correct protocols
    if os.name == 'nt' :
        socket_protocols = socket.IPPROTO_IPV4
    else:
        socket_protocols = socket.IPPROTO_ICMP

    # Create the raw socket
    sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket_protocols)
    sniffer.bind((HOST, 0))

    # Include the IP in capture
    sniffer.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL)

    # if using windows, turn on promiscious mode
    if os.name == 'nt':
        sniffer.ioctl(socket.SIO_RCVALL, socket.SIO_RCVALL_ON)
        
    print("[*] Sniffer is listening... Press Ctrl + C to stop.")

    try:

        print(sniffer.recvfrom(65535))
    
    except KeyboardInterrupt:
        print("\n[*] Sniffing stop by user.")

    finally:

        if os.name == 'nt' :
            sniffer.ioctl(socket.SIO_RCVALL, socket.SIO_RCVALL_OFF)
        sniffer.close()

if __name__ == '__name__' :
    main()