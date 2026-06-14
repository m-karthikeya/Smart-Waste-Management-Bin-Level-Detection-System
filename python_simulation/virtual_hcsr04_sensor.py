class VirtualHCSR04Sensor:
    """
    Simulates HC-SR04 sensor.
    """

    def __init__(self, waste_bin):

        self.waste_bin = waste_bin

    def measure_distance(self):

        distance = (
            self.waste_bin.bin_height
            -
            self.waste_bin.get_waste_height()
        )

        return round(distance, 2)