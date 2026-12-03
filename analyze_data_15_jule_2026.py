import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm


from scripts.read_from_txt import read_txt_xy,read_txt_xyz
from scripts.create_map_and_save import create_map_and_save
from scripts.create_folder import create_date_folder
from scripts.slice_current import slice_current


DATA_FOLDER=r'C:\Users\namys\Documents\DATA\July-08-2026_time_18-37-25'

CURRENT_START=100
CURRENT_STOP=500
CURRENT_STEP=20
CURRENTS = np.arange(CURRENT_START, CURRENT_STOP, CURRENT_STEP)

DELAY_START=0
DELAY_STOP=330
DELAY_STEP=5
DELAYS = np.arange(DELAY_START, DELAY_STOP, DELAY_STEP)

# for current in tqdm(CURRENTS, desc='Прогресс Current'):
#     for delay in DELAYS:
#         OSC_TXT_FILE_PATH=rf"C:\Users\namys\Documents\DATA\July-08-2026_time_18-37-25\oscilloscope_measurements\current_{current}mA\osc_average_delay_{delay}ps_current_{current}mA.txt"
        
#         time_arr, voltage_arr = read_txt_xy(full_path=OSC_TXT_FILE_PATH)
        
        
OSC_MAP_DATA=r"C:\Users\namys\Documents\DATA\July-08-2026_time_18-37-25\maps\osc_max_freq_10GHz.txt"

current_arr, delay_arr, freq_arr = read_txt_xyz(OSC_MAP_DATA,7)
SLICE_CURRENT=300
delay_slice, freq_slice = slice_current(slice_current=SLICE_CURRENT, current_arr=current_arr, delay_arr=delay_arr, freq_arr=freq_arr)

plt.plot(delay_slice, freq_slice)


plt.show()