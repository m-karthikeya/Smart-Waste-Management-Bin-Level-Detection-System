import random


class VirtualWasteBin:
    """
    Simulates a real waste bin.
    Waste accumulates gradually.
    """

    def __init__(self, bin_height=50):

        self.bin_height = bin_height

        self.current_waste_height = 0

    def add_waste(self):

        increase = random.uniform(0.5, 3.0)

        self.current_waste_height += increase

        if self.current_waste_height > self.bin_height:

            self.current_waste_height = self.bin_height

    def collect_waste(self):

        self.current_waste_height = 0

    def get_waste_height(self):

        return round(
            self.current_waste_height,
            2
        )