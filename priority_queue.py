import heapq


class PriorityQueue:
    def __init__(self):
        self.priority_queue = []
        self.item_finder = {}
        self.unique_id = 0
    

    def put(self, item, priority):
        if item in self.item_finder:
            raise KeyError("Item already in PriorityQueue.")

        self.item_finder[item] = self.unique_id
        heapq.heappush(self.priority_queue, (priority, self.unique_id, item))
        self.unique_id += 1
    

    def pop(self):
        while self.priority_queue:
            _, id, item = heapq.heappop(self.priority_queue)
            if item in self.item_finder and id == self.item_finder[item]:
                self.item_finder.pop(item)
                return item
            
        raise KeyError("PriorityQueue is empty")
    

    def update(self, item, priority):
        if item not in self.item_finder:
            raise KeyError("Item is not in PriorityQueue.")
        
        self.item_finder[item] = self.unique_id
        heapq.heappush(self.priority_queue, (priority, self.unique_id, item))
        self.unique_id += 1


    def empty(self):
        if not self.item_finder:
            self.priority_queue = []  # Reset
            self.unique_id = 0  # Reset

        return not self.item_finder
    