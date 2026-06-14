class VirtualIndicators:

    def get_led_state(
        self,
        fill_percentage
    ):

        if fill_percentage < 30:

            return "GREEN"

        elif fill_percentage < 70:

            return "YELLOW"

        return "RED"

    def get_buzzer_state(
        self,
        collection_required
    ):

        if collection_required:

            return "ACTIVE"

        return "OFF"