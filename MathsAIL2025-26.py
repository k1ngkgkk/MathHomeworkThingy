import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# Input initial values thingy
mi = float(input("Enter initial slope m: "))
ci = float(input("Enter initial intercept c: "))

x = np.linspace(-10, 10, 400)

# Create sliders
m_slider = widgets.FloatSlider(value=mi, min=-5, max=5, step=0.1, description='Slope (m):')
c_slider = widgets.FloatSlider(value=ci, min=-10, max=10, step=0.1, description='Intercept (c):')

output = widgets.Output()

def update_plot(change=None):
    with output:
        clear_output(wait=True)
        m = m_slider.value
        c = c_slider.value

        plt.figure(figsize=(6, 6))
        plt.plot(x, m * x + c, lw=2, color='tab:blue')
        plt.xlim(-10, 10)
        plt.ylim(-10, 10)
        plt.gca().set_aspect('equal', adjustable='box')
        plt.grid(True)
        plt.xlabel("x-axis")
        plt.ylabel("y-axis")
        plt.title(f"y = {m:.2f}x + {c:.2f}")
        plt.show()

# Initial drawing of graph thingy
update_plot()

# Attach slider events
m_slider.observe(update_plot, names='value')
c_slider.observe(update_plot, names='value')

display(m_slider, c_slider, output)
