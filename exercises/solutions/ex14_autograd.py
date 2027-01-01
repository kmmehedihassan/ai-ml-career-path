"""Exercise 14: a tiny autograd engine. This is what PyTorch does, for scalars."""

import math


class Value:
    """A number that remembers how it was made, so gradients can flow back.

    Each operation creates a new Value whose _backward function ADDS
    (local slope * out.grad) to the grad of each parent. Use +=, never =,
    because a value can be used more than once.
    """

    def __init__(self, data, parents=()):
        self.data = float(data)
        self.grad = 0.0
        self._parents = parents
        self._backward = lambda: None

    def __add__(self, other):
        """Return self + other. Both local slopes are 1."""
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))

        def backward():
            self.grad += out.grad
            other.grad += out.grad

        out._backward = backward
        return out

    def __mul__(self, other):
        """Return self * other. Each local slope is the OTHER number."""
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))

        def backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad

        out._backward = backward
        return out

    def tanh(self):
        """Return tanh(self). The local slope is 1 - tanh(x) ** 2."""
        t = math.tanh(self.data)
        out = Value(t, (self,))

        def backward():
            self.grad += (1 - t ** 2) * out.grad

        out._backward = backward
        return out

    def backward(self):
        """Set self.grad to 1, then run _backward from the output to the inputs.

        Each node must run only after every node that uses it. Build a
        topological order (parents first) and walk it in reverse.
        """
        order, seen = [], set()

        def visit(node):
            if node not in seen:
                seen.add(node)
                for parent in node._parents:
                    visit(parent)
                order.append(node)

        visit(self)
        self.grad = 1.0
        for node in reversed(order):
            node._backward()

    def __radd__(self, other):
        return self + other

    def __rmul__(self, other):
        return self * other
