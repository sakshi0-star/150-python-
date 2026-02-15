class stack:
    def __init__(self):
        self.stack = []

    def push(self,values):
        self.stack.append(values)
        print("pushed [values] onto stack")

    def pop(self):
        if self.is_empty():
            return "stack underflow"
        return self.stack.pop()
    def peek(self):
        if self.is_empty():
            return "stack is empty"
        return self.stack[-1]
    def is_empty(self):
        return len(self.stack)==0
    def display(self):
        print("stack:" , self.stack)
s = stack()
s.push(10)
s.push(20)
s.push(40)
s.display()
print(s.pop())
print(s.peek)
s.display()