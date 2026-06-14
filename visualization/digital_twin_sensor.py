from matplotlib.patches import (
    Circle,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon
)


class DigitalTwinSensor:

    def __init__(
        self,
        ax,
        sensor_distance,
        waste_surface_y
    ):

        self.ax = ax

        self.sensor_distance = (
            sensor_distance
        )

        self.waste_surface_y = (
            waste_surface_y
        )

        self.sensor_x = 52

        self.sensor_y = 88

    def draw_sensor_housing(self):

        housing = FancyBboxPatch(
            (
                36,
                78
            ),
            32,
            10,
            boxstyle="round,pad=0.5"
        )

        self.ax.add_patch(
            housing
        )

    def draw_ultrasonic_transducers(
        self
    ):

        left_outer = Circle(
            (
                45,
                87
            ),
            2.5
        )

        right_outer = Circle(
            (
                59,
                87
            ),
            2.5
        )

        left_inner = Circle(
            (
                45,
                87
            ),
            1.3
        )

        right_inner = Circle(
            (
                59,
                87
            ),
            1.3
        )

        self.ax.add_patch(
            left_outer
        )

        self.ax.add_patch(
            right_outer
        )

        self.ax.add_patch(
            left_inner
        )

        self.ax.add_patch(
            right_inner
        )

    def draw_sensor_label(self):

        self.ax.text(
            52,
            88,
            "HC-SR04 ULTRASONIC SENSOR",
            fontsize=12,
            fontweight="bold",
            ha="center"
        )

    def draw_measurement_beam(
        self
    ):

        beam = Polygon(
            [
                (
                    49,
                    84
                ),
                (
                    55,
                    84
                ),
                (
                    58,
                    self.waste_surface_y
                ),
                (
                    46,
                    self.waste_surface_y
                )
            ],
            alpha=0.15
        )

        self.ax.add_patch(
            beam
        )

    def draw_distance_arrow(
        self
    ):

        arrow = FancyArrowPatch(
            (
                self.sensor_x,
                82
            ),
            (
                self.sensor_x,
                self.waste_surface_y
            ),
            arrowstyle="<->",
            mutation_scale=25,
            linewidth=2
        )

        self.ax.add_patch(
            arrow
        )

        midpoint_y = (
            (
                82
                +
                self.waste_surface_y
            )
            / 2
        )

        distance_box = (
            FancyBboxPatch(
                (
                    56,
                    midpoint_y - 2
                ),
                14,
                4,
                boxstyle="round,pad=0.3"
            )
        )

        self.ax.add_patch(
            distance_box
        )

        self.ax.text(
            63,
            midpoint_y,
            (
                f"{self.sensor_distance:.2f} cm"
            ),
            fontsize=11,
            fontweight="bold",
            ha="center",
            va="center"
        )

    def draw_wave_visualization(
        self
    ):

        for width in [

            2,
            4,
            6

        ]:

            left_arc = Polygon(
                [
                    (
                        45,
                        84
                    ),
                    (
                        45 - width,
                        80
                    ),
                    (
                        45,
                        76
                    )
                ],
                fill=False
            )

            right_arc = Polygon(
                [
                    (
                        59,
                        84
                    ),
                    (
                        59 + width,
                        80
                    ),
                    (
                        59,
                        76
                    )
                ],
                fill=False
            )

            self.ax.add_patch(
                left_arc
            )

            self.ax.add_patch(
                right_arc
            )

    def draw_measurement_text(
        self
    ):

        self.ax.text(
            52,
            78,
            (
                "Ultrasonic Pulse"
            ),
            fontsize=10,
            ha="center"
        )

        self.ax.text(
            52,
            75,
            (
                "Distance Measurement"
            ),
            fontsize=10,
            ha="center"
        )

    def draw(self):

        self.draw_sensor_housing()

        self.draw_ultrasonic_transducers()

        self.draw_sensor_label()

        self.draw_wave_visualization()

        self.draw_measurement_beam()

        self.draw_distance_arrow()

        self.draw_measurement_text()