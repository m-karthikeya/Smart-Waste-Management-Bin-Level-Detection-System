from matplotlib.patches import (
    Rectangle,
    Circle,
    FancyBboxPatch
)


class DigitalTwinESP32:

    def __init__(
        self,
        ax,
        fill_level,
        status,
        led_state,
        buzzer_state,
        collection_required
    ):

        self.ax = ax

        self.fill_level = fill_level

        self.status = status

        self.led_state = led_state

        self.buzzer_state = buzzer_state

        self.collection_required = (
            collection_required
        )

    def draw_esp32_board(self):

        board = FancyBboxPatch(
            (
                60,
                42
            ),
            30,
            30,
            boxstyle="round,pad=0.6"
        )

        self.ax.add_patch(
            board
        )

        self.ax.text(
            75,
            68,
            "ESP32",
            fontsize=18,
            fontweight="bold",
            ha="center"
        )

        self.ax.text(
            75,
            64,
            "Microcontroller",
            fontsize=10,
            ha="center"
        )

        for y in range(
            45,
            69,
            2
        ):

            left_pin = Rectangle(
                (
                    59,
                    y
                ),
                1,
                0.6
            )

            right_pin = Rectangle(
                (
                    90,
                    y
                ),
                1,
                0.6
            )

            self.ax.add_patch(
                left_pin
            )

            self.ax.add_patch(
                right_pin
            )

    def draw_fill_gauge(self):

        self.ax.text(
            64,
            58,
            "Fill Level",
            fontsize=10
        )

        gauge_bg = Rectangle(
            (
                64,
                54
            ),
            16,
            2
        )

        self.ax.add_patch(
            gauge_bg
        )

        gauge_fill = Rectangle(
            (
                64,
                54
            ),
            (
                16
                *
                (
                    self.fill_level
                    /
                    100
                )
            ),
            2
        )

        self.ax.add_patch(
            gauge_fill
        )

        self.ax.text(
            82,
            55,
            (
                f"{self.fill_level:.0f}%"
            ),
            fontsize=11,
            fontweight="bold"
        )

    def draw_status_badge(self):

        badge = FancyBboxPatch(
            (
                64,
                48
            ),
            18,
            4,
            boxstyle="round,pad=0.3"
        )

        self.ax.add_patch(
            badge
        )

        self.ax.text(
            73,
            50,
            self.status,
            fontsize=11,
            fontweight="bold",
            ha="center"
        )

    def draw_led_indicator(self):

        self.ax.text(
            64,
            43,
            "LED Status",
            fontsize=10
        )

        if self.led_state == "GREEN":

            led_color = "green"

        elif self.led_state == "YELLOW":

            led_color = "gold"

        else:

            led_color = "red"

        led = Circle(
            (
                68,
                39
            ),
            2.2,
            color=led_color
        )

        self.ax.add_patch(
            led
        )

        self.ax.text(
            73,
            39,
            self.led_state,
            fontsize=11,
            va="center"
        )

    def draw_buzzer_module(self):

        self.ax.text(
            64,
            33,
            "Alarm",
            fontsize=10
        )

        buzzer = Circle(
            (
                68,
                29
            ),
            2.2
        )

        self.ax.add_patch(
            buzzer
        )

        self.ax.text(
            73,
            29,
            self.buzzer_state,
            fontsize=11,
            fontweight="bold",
            va="center"
        )

    def draw_collection_decision(self):

        panel = FancyBboxPatch(
            (
                60,
                15
            ),
            30,
            10,
            boxstyle="round,pad=0.5"
        )

        self.ax.add_patch(
            panel
        )

        if self.collection_required:

            truck_body = Rectangle(
                (
                    71,
                    20
                ),
                5,
                2
            )

            truck_cabin = Rectangle(
                (
                    76,
                    20.5
                ),
                2,
                1.5
            )

            wheel_1 = Circle(
                (
                    72,
                    19.8
                ),
                0.35
            )

            wheel_2 = Circle(
                (
                    77,
                    19.8
                ),
                0.35
            )

            self.ax.add_patch(
                truck_body
            )

            self.ax.add_patch(
                truck_cabin
            )

            self.ax.add_patch(
                wheel_1
            )

            self.ax.add_patch(
                wheel_2
            )

            self.ax.text(
                75,
                17,
                "COLLECTION REQUIRED",
                fontsize=11,
                fontweight="bold",
                ha="center"
            )

        else:

            self.ax.text(
                75,
                20,
                "✓",
                fontsize=20,
                ha="center"
            )

            self.ax.text(
                75,
                17,
                "BIN OK",
                fontsize=11,
                fontweight="bold",
                ha="center"
            )

    def draw(self):

        self.draw_esp32_board()

        self.draw_fill_gauge()

        self.draw_status_badge()

        self.draw_led_indicator()

        self.draw_buzzer_module()

        self.draw_collection_decision()