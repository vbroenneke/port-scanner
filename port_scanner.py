import socket
target = '127.0.0.1'
ports = {22: 'SSH', 80: 'HTTP', 135: 'Windows RPC', 443: 'HTTPS', 445: 'SMB', 1234: 'LM Studio', 3389: 'RDP' } 
open_ports = []
for port in ports:
    s = socket.socket()
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    s.close()
    if result == 0: 
        open_ports.append(port)
        print(f'Port {port} ({ports[port]}): Open')
    else:
        print(f'Port {port} ({ports[port]}): Closed')
print(f'Found {len(open_ports)} open port(s): {open_ports}')