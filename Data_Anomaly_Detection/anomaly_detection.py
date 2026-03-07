import pandas as pd

data = pd.read_csv("network_logs.csv")

print("Primeras filas del dataset:\n")
print(data.head())

avg_connections = data["connections"].mean()

print("\nPromedio de conexiones:", avg_connections)

print("\nIPs con actividad anómala:\n")

anomalies = data[data["connections"] > avg_connections * 2]

print(anomalies)