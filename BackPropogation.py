import numpy as np

X = np.array([[2,9],[1,5],[3,6]])
y = np.array([[92],[86],[89]]) / 100

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def derivatives_sigmoid(x):
    return x * (1 - x)

epoch = 10000
lr = 0.1

input_neurons = 2
hidden_neurons = 3
output_neurons = 1

wh = np.random.uniform(size=(input_neurons, hidden_neurons))
bh = np.random.uniform(size=(1, hidden_neurons))
wo = np.random.uniform(size=(hidden_neurons, output_neurons))
bo = np.random.uniform(size=(1, output_neurons))

for i in range(epoch):
    h_in = np.dot(X, wh) + bh
    h_act = sigmoid(h_in)

    o_in = np.dot(h_act, wo) + bo
    output = sigmoid(o_in)

    error = y - output
    d_output = error * derivatives_sigmoid(output)

    hidden_error = d_output.dot(wo.T)
    d_hidden = hidden_error * derivatives_sigmoid(h_act)

    wo += h_act.T.dot(d_output) * lr
    bo += np.sum(d_output, axis=0, keepdims=True) * lr
    wh += X.T.dot(d_hidden) * lr
    bh += np.sum(d_hidden, axis=0, keepdims=True) * lr

print("Predicted Output:\n", output)
