import pandas as pd


class DigitalTwinData:

    def __init__(
        self,
        csv_file="data/bin_log.csv"
    ):

        self.csv_file = csv_file

        self.df = pd.read_csv(
            self.csv_file
        )

    def get_latest_record(self):

        return self.df.iloc[-1]

    def get_showcase_record(self):
        """
        For GitHub screenshots we want
        the most interesting state.

        Select highest fill level.
        """

        index = (
            self.df[
                "Bin Fill Level (%)"
            ].idxmax()
        )

        return self.df.loc[index]

    def get_statistics(self):

        return {

            "average_fill": round(
                self.df[
                    "Bin Fill Level (%)"
                ].mean(),
                2
            ),

            "maximum_fill": round(
                self.df[
                    "Bin Fill Level (%)"
                ].max(),
                2
            ),

            "minimum_fill": round(
                self.df[
                    "Bin Fill Level (%)"
                ].min(),
                2
            ),

            "total_readings": len(
                self.df
            ),

            "collection_events": int(
                self.df[
                    "Collection Required"
                ].sum()
            )
        }

    def get_visualization_data(
        self
    ):

        record = (
            self.get_showcase_record()
        )

        stats = (
            self.get_statistics()
        )

        return {

            "fill_level": float(
                record[
                    "Bin Fill Level (%)"
                ]
            ),

            "status": str(
                record[
                    "Bin Occupancy Status"
                ]
            ),

            "waste_height": float(
                record[
                    "Waste Height (cm)"
                ]
            ),

            "sensor_distance": float(
                record[
                    "Waste Surface Distance (cm)"
                ]
            ),

            "collection_required": bool(
                record[
                    "Collection Required"
                ]
            ),

            "led_state": str(
                record[
                    "LED State"
                ]
            ),

            "buzzer_state": str(
                record[
                    "Buzzer State"
                ]
            ),

            "statistics": stats
        }