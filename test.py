from scripts.plot_filtered_frequency_map import plot_filtered_frequency_map
from scripts.read_from_txt import read_txt_xyz

current_arr, delay_arr, freq_arr = read_txt_xyz(full_path=r"C:\Users\namys\Downloads\osc_mean_freq.txt", header=7)

current_data=[current_arr, 'Current, mA']
delay_data = [delay_arr, 'Delay, ps']
freq_data = [freq_arr, 'Frequency, GHz']


plot_filtered_frequency_map(
    current_data=current_data, 
    delay_data=delay_data, 
    freq_data=freq_data, 
    freq_min=None, 
    freq_max=10, 
    filename='osc_max_freq_10GHz', 
    save_folder=r"C:\Users\namys\Downloads", 
    show_plot=False,
    map_title='OSC: Max freq = 10GHz'
)