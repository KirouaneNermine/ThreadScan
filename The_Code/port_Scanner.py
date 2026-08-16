import socket , threading , queue
from datetime import datetime
import argparse

# threading.lock() prevents 2 threads from writing to open_ports.append()
# so we dont have "race condition"

locker = threading.Lock()

q = queue.Queue()
for port in range(1 , 1001):
    q.put(port)

open_ports = []

def machine(target_ip , port_queue ,timeout):
    while not port_queue.empty():
        try:
            port = port_queue.get_nowait()
        except queue.Empty:
            return
        #getting the port from the queue
        scan_port(target_ip, port , timeout)
        port_queue.task_done()


def scan_port(target_ip, port , timeout):
    s = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
    s.settimeout(timeout)
    #s.settimeout(0.6) example

    try:
        s.connect((target_ip, port))
        #s.connect((197.168.35.1, 80)) this is example

        try:
            service = socket.getservbyport(port , "tcp")
        except OSError:
            service = "unknown"

        with locker:
            open_ports.append((port , service))
    
    except socket.timeout:
        pass
    except ConnectionRefusedError:
        #the os send connection refused
        #port closed
        pass
    except OSError as e:
        #running many threads at once
        pass
    finally:
        s.close()

#build in var __name__ if the file is imported into a script
#this will ise __name__ instead of __main__

if __name__ == "__main__":
    target_ip = "192.168.1.52"   # replace with your target
    num_threads = 50
    timeout = 0.5

    threads = []
    for _ in range(num_threads):
        t = threading.Thread(target=machine, args=(target_ip, q, timeout))
        #this take a func as a target and args it take the  ip , the queue  and the timeout
        # t is handler 
        # t have a name and can start 
        t.start() 
        #start handling
        #having many threads  in [] 
        threads.append(t) # waiting after handling

    for t in threads:
        t.join() # look like
        # while(wait(-1));

    open_ports.sort()
    for port, service in open_ports:
        print(f"Port {port} open ({service})")