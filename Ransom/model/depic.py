import pickle

# Open the .pckl file for reading in binary mode
with open("dnn_history.pckl", "rb") as file:
    # Load the serialized data and reconstruct the Python object
    obj = pickle.load(file)
print(obj)
