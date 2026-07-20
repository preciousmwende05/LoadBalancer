import hashlib
import bisect

class ConsistentHash:
    #Implements a Consistent Hash Ring for the Load Balancer.

     def __init__(self, ring_size=512, virtual_nodes=9):
        #Initializes the hash ring.

        self.ring_size = ring_size
        self.virtual_nodes = virtual_nodes

        # Stores slot -> server mapping
        self.ring = {}

        # Stores all occupied slots in sorted order
        self.sorted_slots = []

     def hash_value(self, key):
     # Returns a hash value between 0 and 511.

        hash_object = hashlib.md5(key.encode())
        hash_int = int(hash_object.hexdigest(), 16)
        return hash_int % self.ring_size

     def add_server(self, server_name):
        #Adds a server and its virtual nodes to the ring.

        for i in range(self.virtual_nodes):
            virtual_server = f"{server_name}#{i}"
            slot = self.hash_value(virtual_server)
            self.ring[slot] = server_name
            bisect.insort(self.sorted_slots, slot)

     

     def get_server(self, request_id):
    # Returns the server responsible for a request.

        if not self.sorted_slots:
         return None

        slot = self.hash_value(request_id)

        index = bisect.bisect_right(self.sorted_slots, slot)

        if index == len(self.sorted_slots):
         index = 0

        return self.ring[self.sorted_slots[index]]
    
     def get_servers(self):
    #Returns a list of unique servers currently in the hash ring.
      return list(set(self.ring.values()))
  
     def remove_server(self, server_name):
    #Removes a server and all its virtual nodes from the hash ring.

      for i in range(self.virtual_nodes):
        virtual_server = f"{server_name}#{i}"
        slot = self.hash_value(virtual_server)

        if slot in self.ring:
            del self.ring[slot]
            self.sorted_slots.remove(slot)

if __name__ == "__main__":

        ring = ConsistentHash()

        ring.add_server("server1")
        ring.add_server("server2")
        ring.add_server("server3")

        print(ring.ring)
        print(ring.sorted_slots)

        print(ring.get_server("request1"))
        print(ring.get_server("request2"))
        print(ring.get_server("request3"))