import pandas as pd
from collections import Counter
from pprint import pprint
import math

# Read dataset
df = pd.read_csv("PlayTennis.csv")
print(df)

# --------------------- ENTROPY FUNCTIONS ---------------------

def entropy(probs):
    return sum(-p * math.log(p, 2) for p in probs)

def entropy_of_list(a_list):
    cnt = Counter(a_list)
    num_instances = len(a_list)
    probs = [x / num_instances for x in cnt.values()]
    return entropy(probs)

# Initial total entropy
total_entropy = entropy_of_list(df['Play Tennis'])
print("Total Entropy:", total_entropy)

# --------------------- INFORMATION GAIN -----------------------

def information_gain(df, split_attribute, target_attribute):
    df_split = df.groupby(split_attribute)

    nobs = len(df.index) * 1.0

    df_agg = df_split.agg({
        target_attribute: [
            lambda x: entropy_of_list(x),
            lambda x: len(x) / nobs
        ]
    })[target_attribute]

    # Calculate weighted entropy
    avg_info = sum(df_agg['<lambda_0>'] * df_agg['<lambda_1>'])

    old_entropy = entropy_of_list(df[target_attribute])

    return old_entropy - avg_info

# ------------------- ID3 MAIN FUNCTION -----------------------

def id3(df, target_attribute, attribute_names, default_class=None):
    cnt = Counter(df[target_attribute])

    # Case 1: all examples → same class
    if len(cnt) == 1:
        return next(iter(cnt))

    # Case 2: no attributes left
    if len(attribute_names) == 0:
        return default_class

    # Set default class
    default_class = max(cnt.keys())

    # Compute IG for each attribute
    gains = [information_gain(df, attr, target_attribute)
             for attr in attribute_names]

    # Best attribute is max IG
    index_of_max = gains.index(max(gains))
    best_attr = attribute_names[index_of_max]

    tree = {best_attr: {}}

    # Remaining attributes
    remaining_attrs = [attr for attr in attribute_names if attr != best_attr]

    # Build subtree
    for attr_val, subset in df.groupby(best_attr):
        subtree = id3(subset, target_attribute, remaining_attrs, default_class)
        tree[best_attr][attr_val] = subtree

    return tree

# ------------------- BUILD THE TREE --------------------------

attribute_names = list(df.columns)
attribute_names.remove('Play Tennis')

tree = id3(df, 'Play Tennis', attribute_names)

print("\nResultant Decision Tree:")
pprint(tree)

# ------------------- CLASSIFICATION FUNCTION -----------------

def classify(instance, tree, default=None):
    attribute = next(iter(tree))

    if instance[attribute] in tree[attribute]:
        result = tree[attribute][instance[attribute]]
        if isinstance(result, dict):
            return classify(instance, result)
        else:
            return result
    else:
        return default

# ------------------- TESTING ON NEW DATA ---------------------

test_data = {
    'Outlook': ['Rain', 'Sunny'],
    'Temperature': ['Mild', 'Hot'],
    'Humidity': ['High', 'High'],
    'Wind': ['Weak', 'Weak']
}

df_test = pd.DataFrame(test_data)
df_test['Predicted'] = df_test.apply(classify, axis=1, args=(tree, 'No'))

print("\nTest Predictions:")
print(df_test)
