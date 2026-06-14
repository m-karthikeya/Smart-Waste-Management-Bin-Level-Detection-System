import os

import pandas as pd


class WasteDataLogger:

    def __init__(self):

        self.file_path = "data/bin_log.csv"

        os.makedirs(
            "data",
            exist_ok=True
        )

    def save(
        self,
        record
    ):

        df = pd.DataFrame(
            [record]
        )

        if not os.path.exists(
            self.file_path
        ):

            df.to_csv(
                self.file_path,
                index=False
            )

        else:

            df.to_csv(
                self.file_path,
                mode="a",
                header=False,
                index=False
            )