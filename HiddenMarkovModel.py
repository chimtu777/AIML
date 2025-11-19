import numpy as np
import pandas as pd
import itertools

states = ['sleeping', 'eating', 'walking']
hidden_states = ['healthy', 'sick']

pi = [0.5, 0.5]
state_space = pd.Series(pi, index=hidden_states)
print(state_space)

a_df = pd.DataFrame([
    [0.7, 0.3],
    [0.4, 0.6]
], columns=hidden_states, index=hidden_states)

print(a_df)

b_df = pd.DataFrame([
    [0.2, 0.6, 0.2],
    [0.4, 0.1, 0.5]
], columns=states, index=hidden_states)

print(b_df)
