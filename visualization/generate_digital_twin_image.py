import os

import matplotlib.pyplot as plt

from visualization.digital_twin_data import (
    DigitalTwinData
)

from visualization.digital_twin_bin import (
    DigitalTwinBin
)

from visualization.digital_twin_sensor import (
    DigitalTwinSensor
)

from visualization.digital_twin_esp32 import (
    DigitalTwinESP32
)

from visualization.digital_twin_statistics import (
    DigitalTwinStatistics
)


OUTPUT_FILE = (
    "images/virtual_iot_digital_twin.png"
)


def create_canvas():

    fig = plt.figure(
        figsize=(18, 11)
    )

    ax = fig.add_subplot(
        111
    )

    ax.set_xlim(
        0,
        100
    )

    ax.set_ylim(
        0,
        100
    )

    ax.axis(
        "off"
    )

    return fig, ax


def draw_title(ax):

    ax.text(
        50,
        98,
        (
            "SMART WASTE MANAGEMENT & "
            "BIN LEVEL DETECTION SYSTEM"
        ),
        fontsize=22,
        fontweight="bold",
        ha="center"
    )

    ax.text(
        50,
        94,
        (
            "Virtual IoT Digital Twin "
            "(ESP32 + HC-SR04)"
        ),
        fontsize=12,
        ha="center"
    )

    ax.plot(
        [5, 95],
        [91, 91],
        linewidth=1.5
    )


def generate_image():

    data_loader = (
        DigitalTwinData()
    )

    data = (
        data_loader
        .get_visualization_data()
    )

    fig, ax = (
        create_canvas()
    )

    draw_title(ax)

    bin_visual = (
        DigitalTwinBin(
            ax=ax,
            fill_level=data[
                "fill_level"
            ],
            waste_height=data[
                "waste_height"
            ]
        )
    )

    waste_surface_y = (
        bin_visual.draw()
    )

    sensor_visual = (
        DigitalTwinSensor(
            ax=ax,
            sensor_distance=data[
                "sensor_distance"
            ],
            waste_surface_y=
            waste_surface_y
        )
    )

    sensor_visual.draw()

    esp32_visual = (
        DigitalTwinESP32(
            ax=ax,

            fill_level=data[
                "fill_level"
            ],

            status=data[
                "status"
            ],

            led_state=data[
                "led_state"
            ],

            buzzer_state=data[
                "buzzer_state"
            ],

            collection_required=data[
                "collection_required"
            ]
        )
    )

    esp32_visual.draw()

    statistics_visual = (
        DigitalTwinStatistics(
            ax=ax,
            statistics=data[
                "statistics"
            ]
        )
    )

    statistics_visual.draw()

    os.makedirs(
        "images",
        exist_ok=True
    )

    plt.savefig(
        OUTPUT_FILE,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print()

    print(
        "Digital Twin Image Generated"
    )

    print(
        f"Saved To: {OUTPUT_FILE}"
    )


if __name__ == "__main__":

    generate_image()