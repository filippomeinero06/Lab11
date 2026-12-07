from model.model import Model

model = Model()
model.build_graph(1960)

"""print(model.G.nodes())

components = model.get_num_connected_components()
for c in components:
    print(c)"""

"""start = None
for s in model.G.nodes():
    start = s
    break


albero = model.get_reachable(start)

for s in albero.nodes():
    print(type(s))"""

nodes = model.get_nodes()
for n in nodes:
    print(n)