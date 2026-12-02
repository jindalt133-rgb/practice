class Connection:
    def __init__(self, id):
        self.id = id
        self.in_use = False

    def connect(self):
        print(f"Connection {self.id} in use.")

    def disconnect(self):
        print(f"Connection {self.id} released.")

class ConnectionPool:
    def __init__(self, size):
        self.pool = [Connection(i) for i in range(size)]

    def acquire(self):
        for conn in self.pool:
            if not conn.in_use:
                conn.in_use = True
                conn.connect()
                return conn
        print("No available connections!")
        return None

    def release(self, conn):
        conn.in_use = False
        conn.disconnect()

# Usage
if __name__ == "__main__":
    pool = ConnectionPool(2)  # 2 connections ready

    conn1 = pool.acquire()    # Connection 0 in use.
    conn2 = pool.acquire()    # Connection 1 in use.
    conn3 = pool.acquire()    # No available connections!

    pool.release(conn1)       # Connection 0 released.
    conn4 = pool.acquire()    # Connection 0 in use.