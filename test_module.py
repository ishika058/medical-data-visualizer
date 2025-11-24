import unittest
import medical_data_visualizer
import matplotlib as mpl

class CatPlotTestCase(unittest.TestCase):
    def test_cat_plot(self):
        fig = medical_data_visualizer.draw_cat_plot()
        self.assertIsInstance(fig, mpl.figure.Figure, "The cat plot should return a matplotlib Figure object.")

class HeatMapTestCase(unittest.TestCase):
    def test_heat_map(self):
        fig = medical_data_visualizer.draw_heat_map()
        self.assertIsInstance(fig, mpl.figure.Figure, "The heat map should return a matplotlib Figure object.")

if __name__ == "__main__":
    unittest.main()
