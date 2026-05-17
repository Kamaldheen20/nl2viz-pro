from nl2viz_pro.api import NL2VizPro
viz = NL2VizPro()
viz.load_data('samples/Sales Dataset.csv')
result = viz.visualize('compare profit by product')