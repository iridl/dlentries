#!/usr/local/bin/condarun updatescripts2

import update_utilities as uu
from pathlib import Path
import pandas as pd


DEST_PATH = Path(f"/Data/data23/UCSB/CHIRPS/v3p0")
URL_PATH = f"http://data.chc.ucsb.edu/products/CHIRPS/v3.0/"
FILE_NAME_START = "chirps-v3.0"
for date in pd.date_range(
    uu.previous_month(iter=6), uu.previous_month(), freq="ME"
):
    # Get monthly files
    dest_path = DEST_PATH / "monthly" / "global" / "tifs"
    url_path = f'{URL_PATH}monthly/global/tifs/'
    file = (
        f'{FILE_NAME_START}.{date.strftime("%Y.%m")}.tif'
    )
    download_status = uu.download_file(
        dest_path, file, f'{url_path}{file}',
    )
    print(download_status["message"])
    # Get dekads files
    dest_path = DEST_PATH / "dekads" / "global" / "tifs"
    url_path = f'{URL_PATH}dekads/global/tifs/'
    for dkd in range(1, 4):
        file = (
            f'{FILE_NAME_START}.{date.strftime("%Y.%m")}.{dkd}.tif'
        )
        download_status = uu.download_file(
            dest_path, file, f'{url_path}{file}',
        )
        print(download_status["message"])
    # Get daily files
    for d in range(1, date.days_in_month + 1):
        for v in ["rnl", "sat"]:
            dest_path = DEST_PATH / f'daily{v}' / "global" / "tifs"
            url_path = f'{URL_PATH}daily/final/{v}/{date.year}/'
            file = (
                f'{FILE_NAME_START}.{v}.{date.strftime("%Y.%m")}.{d:02}.tif'
            )
            download_status = uu.download_file(
                dest_path, file, f'{url_path}{file}',
            )
            print(download_status["message"])
