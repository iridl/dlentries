#!/usr/local/bin/condarun updatescripts2

import update_utilities as uu
from pathlib import Path
import pandas as pd
import sys


TRES = sys.argv[1] # monthly, dekads, dailyrnl, dailysat

DEST_PATH = Path(f"/Data/data23/UCSB/CHIRPS/v3p0/{TRES}/global/tifs")
YEAR0 = 1998 if TRES == 'dailysat' else 1981
file_name_start = "chirps-v3.0"
date_format = "%Y.%m"
if TRES.startswith('daily'):
    daily_version = TRES[5:8]
    tres = "daily"
    file_name_start = f'{file_name_start}.{daily_version}'
    date_format = f'{date_format}.%d'
    url_branch = f'final/{daily_version}'
    freq = 'D'
else:
    tres = TRES
    url_branch = f'global/tifs'
    freq = 'ME'
# Note differences between monthly, dekads and daily typical paths:
# https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/tifs/chirps-v3.0.1981.01.tif
# https://data.chc.ucsb.edu/products/CHIRPS/v3.0/dekads/global/tifs/chirps-v3.0.1981.01.1.tif
# https://data.chc.ucsb.edu/products/CHIRPS/v3.0/daily/final/rnl/1981/chirps-v3.0.rnl.1981.01.01.tif
URL_PATH = (
    f"http://data.chc.ucsb.edu/products/CHIRPS/v3.0/{tres}/{url_branch}/"
)
# End year here is arbitrary. The update script goes back 6 months.
for date in pd.date_range(f"{YEAR0}-01-01", "2026-12-01", freq=freq):
    if tres == "dekads" :
        for dkd in range(1, 4):
            file = f'{file_name_start}.{date.strftime(date_format)}.{dkd}.tif'
            download_status = uu.download_file(
                DEST_PATH, file, f'{URL_PATH}{file}'
            )
            print(download_status["message"])
    else:
        url_path = f'{URL_PATH}{date.year}/' if tres == 'daily' else URL_PATH
        file = f'{file_name_start}.{date.strftime(date_format)}.tif'
        downloaded_status = uu.download_file(
            DEST_PATH, file, f'{url_path}{file}'
        )
        print(download_status["message"])
