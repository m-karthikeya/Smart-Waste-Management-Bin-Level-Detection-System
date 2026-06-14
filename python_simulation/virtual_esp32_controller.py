class VirtualESP32Controller:

    def __init__(self, bin_height):

        self.bin_height = bin_height

    def calculate_fill_percentage(
        self,
        distance
    ):

        fill_percentage = (
            (
                self.bin_height
                -
                distance
            )
            /
            self.bin_height
        ) * 100

        return round(
            fill_percentage,
            2
        )

    def determine_status(
        self,
        fill_percentage
    ):

        if fill_percentage < 30:

            return "EMPTY"

        elif fill_percentage < 70:

            return "PARTIALLY FILLED"

        return "FULL"

    def collection_required(
        self,
        fill_percentage
    ):

        return fill_percentage >= 70