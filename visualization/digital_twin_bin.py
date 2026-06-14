from matplotlib.patches import (
    Rectangle,
    Polygon,
    Circle
)

import random


class DigitalTwinBin:

    def __init__(
        self,
        ax,
        fill_level,
        waste_height,
        bin_height=50
    ):

        self.ax = ax

        self.fill_level = fill_level

        self.waste_height = waste_height

        self.bin_height_cm = (
            bin_height
        )

        self.bin_left = 10

        self.bin_bottom = 10

        self.bin_width = 35

        self.bin_height = 60

    def draw_container(self):

        outer_bin = Rectangle(
            (
                self.bin_left,
                self.bin_bottom
            ),
            self.bin_width,
            self.bin_height,
            fill=False,
            linewidth=4
        )

        self.ax.add_patch(
            outer_bin
        )

        lid = Rectangle(
            (
                self.bin_left - 2,
                self.bin_bottom
                +
                self.bin_height
            ),
            self.bin_width + 4,
            4
        )

        self.ax.add_patch(
            lid
        )

    def draw_waste_texture(
        self,
        waste_top_y
    ):

        random.seed(42)

        for _ in range(120):

            x = random.uniform(
                self.bin_left + 1,
                self.bin_left
                +
                self.bin_width
                -
                1
            )

            y = random.uniform(
                self.bin_bottom + 1,
                waste_top_y - 1
            )

            size = random.uniform(
                0.4,
                1.3
            )

            shape = random.choice(
                [
                    "circle",
                    "triangle",
                    "square"
                ]
            )

            if shape == "circle":

                item = Circle(
                    (
                        x,
                        y
                    ),
                    size
                )

            elif shape == "square":

                item = Rectangle(
                    (
                        x,
                        y
                    ),
                    size,
                    size
                )

            else:

                item = Polygon(
                    [
                        (
                            x,
                            y
                        ),
                        (
                            x + size,
                            y
                        ),
                        (
                            x
                            +
                            size / 2,
                            y + size
                        )
                    ]
                )

            self.ax.add_patch(
                item
            )

    def draw_waste(self):

        fill_ratio = (
            self.fill_level
            /
            100
        )

        waste_height_visual = (
            self.bin_height
            *
            fill_ratio
        )

        self.surface_y = (
            self.bin_bottom
            +
            waste_height_visual
        )

        waste_background = Rectangle(
            (
                self.bin_left,
                self.bin_bottom
            ),
            self.bin_width,
            waste_height_visual,
            alpha=0.15
        )

        self.ax.add_patch(
            waste_background
        )

        self.draw_waste_texture(
            self.surface_y
        )

        self.ax.plot(
            [
                self.bin_left,
                self.bin_left
                +
                self.bin_width
            ],
            [
                self.surface_y,
                self.surface_y
            ],
            linewidth=3
        )

    def draw_fill_badge(self):

        center_x = (
            self.bin_left
            +
            self.bin_width
            /
            2
        )

        center_y = (
            self.bin_bottom
            +
            self.bin_height
            /
            2
        )

        self.ax.text(
            center_x,
            center_y,
            f"{self.fill_level:.0f}%",
            fontsize=36,
            fontweight="bold",
            ha="center"
        )

        self.ax.text(
            center_x,
            center_y - 6,
            "FULL",
            fontsize=13,
            ha="center"
        )

        self.ax.text(
            center_x,
            center_y - 10,
            "COLLECTION",
            fontsize=10,
            fontweight="bold",
            ha="center"
        )

        self.ax.text(
            center_x,
            center_y - 13,
            "REQUIRED",
            fontsize=10,
            fontweight="bold",
            ha="center"
        )

    def draw_labels(self):

        self.ax.text(
            self.bin_left - 8,
            self.bin_bottom
            +
            self.bin_height
            /
            2,
            (
                f"Bin Height\n"
                f"{self.bin_height_cm} cm"
            ),
            fontsize=11,
            ha="center"
        )

        self.ax.text(
            self.bin_left
            +
            self.bin_width
            +
            2,
            self.surface_y,
            "Waste Surface",
            fontsize=10,
            va="center"
        )

    def draw(self):

        self.draw_container()

        self.draw_waste()

        self.draw_fill_badge()

        self.draw_labels()

        return self.surface_y