class DistributedCache:
    def __init__(self):
        self.cache = {}

    def put(self, key, value):
        self.cache[key] = value

    def get(self, key):
        return self.cache.get(key)

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]

class Node:
    def __init__(self, id):
        self.id = id
        self.cache = DistributedCache()

    def put(self, key, value):
        self.cache.put(key, value)

    def get(self, key):
        return self.cache.get(key)

    def delete(self, key):
        self.cache.delete(key)

class DistributedCacheSystem:
    def __init__(self):
        self.nodes = {}

    def add_node(self, id):
        self.nodes[id] = Node(id)

    def remove_node(self, id):
        if id in self.nodes:
            del self.nodes[id]

    def put(self, key, value, node_id):
        if node_id in self.nodes:
            self.nodes[node_id].put(key, value)

    def get(self, key, node_id):
        if node_id in self.nodes:
            return self.nodes[node_id].get(key)

    def delete(self, key, node_id):
        if node_id in self.nodes:
            self.nodes[node_id].delete(key)

system = DistributedCacheSystem()
system.add_node(1)
system.add_node(2)

system.put("key1", "value1", 1)
system.put("key2", "value2", 2)

print(system.get("key1", 1))
print(system.get("key2", 2))

system.delete("key1", 1)
print(system.get("key1", 1))

system.remove_node(2)
print(system.get("key2", 2))