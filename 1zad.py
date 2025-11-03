import importlib.metadata

metadata = importlib.metadata.metadata('matplotlib')

for key, value in metadata.items():
    print(f"{key}: {value}")