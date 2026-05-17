from nl2viz_pro import NL2VizPro

viz = NL2VizPro()
viz.load_data("data.csv")

# Query multiple times
viz.visualize("show sales by region")
viz.visualize("profit trend over time")
viz.visualize("distribution of quantities")