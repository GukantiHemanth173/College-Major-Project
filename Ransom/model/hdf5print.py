import h5py

# Open the HDF5 file
import numpy as np
data_matrix = np.random.uniform(-1, 1, size=(10, 3))

# Write data to HDF5
with h5py.File("cnn_weights.hdf5", "w") as data_file:
    data_file.create_dataset("dataset_name", data=data_matrix)
