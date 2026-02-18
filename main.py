import heapq

def heapsort(l):
    s = []
    heapq.heapify(l)
    while(len(l) > 0):
        s.append(heapq.heappop(l))
    return 

def priority_queue():
    people = [
        (3, "Alice"),
        (1, "Bob"),
        (5, "Carol"),
        (4, "Dave")
    ]
    queue = []
    for person in people:
        heapq.heappush(queue, person)
    while(len(queue) > 0):
        extracted = heapq.heappop(queue)
        print(f"Next: {extracted[1]} (priority={extracted[0]})")
        

def main():
    q = [7, 17, 3, 20, 2, 27, 40]
    heapq.heapify(q)
    print(q) # [2, 7, 3, 20, 17, 27, 40]
    m = heapq.heappop(q) 
    print(m) # 2
    print(q) # [3, 7, 27, 20, 17, 40]
    heapq.heappush(q, 10)
    print(q) # [3, 7, 10, 20, 17, 40, 27]
    k = heapq.heapreplace(q, 1)
    print(k)
    print(q)
    l = heapq.heappushpop(q, 0)
    print(l) # 0
    print(q) # [1, 7, 10, 20, 17, 40, 27]
    
    s = heapsort([6,1,7,2,10,8,22,14,6,17,8,11,0,18])
    print(s)
    
    print(heapsort([7, 17, 3, 20, 2, 27, 40]))
    
    priority_queue()

if __name__ == "__main__":
    main()