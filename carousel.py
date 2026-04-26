class DLinkedListNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None

    def getData(self):
        return self.data

    def getNext(self):
        return self.next

    def getPrevious(self):
        return self.previous

    def setData(self, data):
        self.data = data

    def setNext(self, next):
        self.next = next

    def setPrevious(self, previous):
        self.previous = previous


class Carousel:
    def __init__(self):
        self.head = None
        self.current = None

    def add(self, data):
        new_node = DLinkedListNode(data)

        if self.head is None:
            self.head = new_node
            self.current = new_node
            new_node.setNext(new_node)
            new_node.setPrevious(new_node)
       
        else:
            next_node = self.current.getNext()
            self.current.setNext(new_node)
            new_node.setPrevious(self.current)
            new_node.setNext(next_node)
            next_node.setPrevious(new_node)

    def moveNext(self):
        if self.current:
            self.current = self.current.getNext()

    def movePrevious(self):
        if self.current:
            self.current = self.current.getPrevious()

    def getCurrentData(self):
        if self.current:
            return self.current.getData()
        return None

    def __str__(self):
        result = []
        node = self.head
        while True:
            result.append(str(node.getData()))
            node = node.getNext()
            if node == self.head:
                break

        return " ".join(result)
    


def main():
    # Create a carousel
    carousel = Carousel()

    # Add some employees as strings
    carousel.add("Alice, HR, ID:101")
    carousel.add("Bob, Sales, ID:102")
    carousel.add("Charlie, IT, ID:103")
    carousel.add("Diana, Marketing, ID:104")

    # Print the carousel
    print("Full Carousel:")
    print(carousel)

    # Show the current employee
    print("\nCurrent Employee:")
    print(carousel.getCurrentData())

    # Move forward through the carousel
    carousel.moveNext()
    print("\nAfter moving next:")
    print(carousel.getCurrentData())

    # Move backward using movePrevious()
    carousel.movePrevious()
    print("Previous:", carousel.getCurrentData())

if __name__ == "__main__":
    main()