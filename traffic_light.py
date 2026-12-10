
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from IPython.display import display, clear_output
import time

# Traffic light colours
colors = ["red", "yellow", "green"]

# Repeat traffic light sequence
while True:

    for light in colors:

        fig, ax = plt.subplots(figsize=(3, 5))

        # Traffic light body
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)

        ax.add_patch(plt.Rectangle(
            (0.2, 0.05), 0.6, 0.9,
            color="black"
        ))

        # Light positions
        positions = [0.8, 0.5, 0.2]

        for color, pos in zip(colors, positions):

            if color == light:
                light_color = color
            else:
                light_color = "gray"

            ax.add_patch(Circle(
                (0.5, pos), 0.12,
                color=light_color
            ))

        ax.axis("off")

        display(fig)
        plt.close(fig)

        print("Current Light:", light.upper())

        time.sleep(2)
        clear_output(wait=True)
      
