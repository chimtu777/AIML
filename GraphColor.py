colors = ['red', 'blue', 'green', 'yellow', 'black']
states = ['andhra', 'karnataka', 'tamilnadu', 'kerala']

neighbors = {
    'andhra': ['karnataka', 'tamilnadu'],
    'karnataka': ['andhra', 'tamilnadu', 'kerala'],
    'tamilnadu': ['andhra', 'karnataka', 'kerala'],
    'kerala': ['karnataka', 'tamilnadu']
}

colors_of_states = {}

def promising(state, color):
    for neighbor in neighbors[state]:
        if colors_of_states.get(neighbor) == color:
            return False
    return True

def get_color_for_state(state):
    for color in colors:
        if promising(state, color):
            return color

def main():
    for state in states:
        colors_of_states[state] = get_color_for_state(state)
    print(colors_of_states)

main()
