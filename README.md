# ThreadScan

A multithreaded TCP port scanner written in Python, built using `sockets`, `threading`, and `queue` standard libraries.

## Overview

A multi-threaded TCP port scanner written in Python using `socket`, `threading` and `queue`. Ports are spread over a thread pool with a shared queue and a lock is used to guarantee thread safe result collection. * Use specific exception handlers ( ` socket.timeout ` , ` ConnectionRefusedError ` , ` OSError ` ) to properly identify ports as filtered , closed or open instead of a generic error handler .

## How it works

1. Every port in the target range is placed into a `queue.Queue`, acting as a shared work list. "1000 port"
2. A configurable number of worker threads (default: 50) are started, each running the same scanning function. 
3. Each thread pulls the next available port from the queue, attempts a TCP connection, and classifies the result.
4. Open ports are recorded in a shared list, protected by a lock to prevent *race conditions*.
5. Once the queue is empty, all threads are joined and the results are printed, waiting for all the thread to finish

## Usage

```bash
python3 port_scanner.py
```

Edit `target_ip` at the bottom of the script to set the target before running.
example :
  `197.168.76.1`

## Example output

```
Port 22 open (ssh)
Port 80 open (http)
Port 443 open (https)
```

## Requirements

- Python 3.x (standard library only)
