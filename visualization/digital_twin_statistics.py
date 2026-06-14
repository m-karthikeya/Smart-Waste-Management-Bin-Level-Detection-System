from matplotlib.patches import (
    FancyBboxPatch,
    Circle
)


class DigitalTwinStatistics:

    def __init__(
        self,
        ax,
        statistics
    ):

        self.ax = ax

        self.statistics = (
            statistics
        )

    def draw_panel(self):

        panel = FancyBboxPatch(
            (
                58,
                2
            ),
            35,
            13,
            boxstyle="round,pad=0.5"
        )

        self.ax.add_patch(
            panel
        )

    def draw_title(self):

        self.ax.text(
            75.5,
            13,
            "SYSTEM ANALYTICS",
            fontsize=14,
            fontweight="bold",
            ha="center"
        )

    def draw_metrics(self):

        self.ax.text(
            60,
            10,
            (
                f"Avg Fill: "
                f"{self.statistics['average_fill']:.1f}%"
            ),
            fontsize=10
        )

        self.ax.text(
            60,
            7,
            (
                f"Peak Fill: "
                f"{self.statistics['maximum_fill']:.1f}%"
            ),
            fontsize=10
        )

        self.ax.text(
            60,
            4,
            (
                f"Readings: "
                f"{self.statistics['total_readings']}"
            ),
            fontsize=10
        )

        self.ax.text(
            76,
            10,
            (
                f"Min Fill: "
                f"{self.statistics['minimum_fill']:.1f}%"
            ),
            fontsize=10
        )

        self.ax.text(
            76,
            7,
            (
                "Collections: "
                f"{self.statistics['collection_events']}"
            ),
            fontsize=10
        )

    def draw_health_indicator(
        self
    ):

        avg_fill = (
            self.statistics[
                "average_fill"
            ]
        )

        if avg_fill < 40:

            color = "green"

            label = (
                "LOW LOAD"
            )

        elif avg_fill < 70:

            color = "gold"

            label = (
                "MODERATE LOAD"
            )

        else:

            color = "red"

            label = (
                "HIGH LOAD"
            )

        indicator = Circle(
            (
                89,
                4.5
            ),
            1.2,
            color=color
        )

        self.ax.add_patch(
            indicator
        )

        self.ax.text(
            86,
            2.3,
            label,
            fontsize=8,
            ha="center"
        )

    def draw(self):

        self.draw_panel()

        self.draw_title()

        self.draw_metrics()

        self.draw_health_indicator()