import numpy as np
np.random.seed(0)

X = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]

class Dense_Layer:
    def __init__(self, n_input, n_neurons):
        self.weights = 0.10 * np.random.randn(n_input, n_neurons)
        self.biases = np.zeros((1, n_neurons))
    def forward(self, input):
        self.output = np.dot(input, self.weights) + self.biases

layer1  = Dense_Layer(3, 4)
layer2 = Dense_Layer(4, 1)

layer1.forward(X)
layer2.forward(layer1.output)
print(layer2.output)
print(layer2.output.shape)