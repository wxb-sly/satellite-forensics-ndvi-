import os
import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)

FIGURES_DIR = os.path.join(PROJECT_ROOT,'data', 'reports', 'figures')
os.makedirs(FIGURES_DIR, exist_ok=True)

@dataclass
class SatelliteData:
    red_2014: np.ndarray
    nir_2014: np.ndarray
    red_2024: np.ndarray
    nir_2024: np.ndarray


def gen_synth_data_band() -> SatelliteData:
    shape = (100, 100)
    red_2014 = np.random.normal(0.1, 0.05, shape)
    nir_2014 = np.random.normal(0.8, 0.05, shape)
    city_mask = np.zeros(shape)
    city_mask[25:75, 25:75] = 1

    red_2024 = red_2014 * (1 - city_mask) + (np.random.normal(0.6, 0.05, shape) * city_mask)
    nir_2024 = nir_2014 * (1 - city_mask) + (np.random.normal(0.2, 0.05, shape) * city_mask)

    fig, axes = plt.subplots(2, 2, figsize=(10, 10))
    # 2014
    axes[0,0].imshow(red_2014, cmap='gray', vmin=0, vmax=1)
    axes[0,0].set_title('2014 Red Band (Vegetation is Dark)')
    axes[0,1].imshow(nir_2014, cmap='gray', vmin=0, vmax=1)
    axes[0,1].set_title('2014 NIR Band (Vegetation is Bright)')
    # 2024
    axes[1,0].imshow(red_2024, cmap='gray', vmin=0, vmax=1)
    axes[1,0].set_title('2024 Red Band (City is Bright)')
    axes[1,1].imshow(nir_2024, cmap='gray', vmin=0, vmax=1)
    axes[1,1].set_title('2024 NIR Band (City is Dark)')

    plt.savefig(os.path.join(FIGURES_DIR, 'red_nir_band.png'))
    print(f"Band visualization saved at {os.path.join(FIGURES_DIR, 'red_nir_band')}.")

    return SatelliteData(red_2014, nir_2014, red_2024, nir_2024)

def calc_per_loss(data: SatelliteData):
    ndvi_2014 = (data.nir_2014 - data.red_2014) / (data.nir_2014 + data.red_2014)
    ndvi_2024 = (data.nir_2024 - data.red_2024) / (data.nir_2024 + data.red_2024)

    fp2024 = np.sum(ndvi_2024 > 0.4)
    fp2014 = np.sum(ndvi_2014 > 0.4)

    percent_loss = ((fp2024-fp2014)/fp2014 ) * 100

    if fp2014 == 0:
        percent_loss = 0.0  # Avoid division by zero; no baseline to compare
    else:
        percent_loss = ((fp2024 - fp2014) / fp2014) * 100

    print(f"The percentage loss in the forest is {-percent_loss}% over the course of 10 years.")
    return ndvi_2014, ndvi_2024, percent_loss

def gen_destr_evi(ndvi_2014, ndvi_2024, percent_loss):
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    im1 = axes[0].imshow(ndvi_2014, cmap='RdYlGn', vmin=-1, vmax=1)
    axes[0].set_title('2014: Healthy Catchment (Forest)', fontsize=14)
    axes[0].axis('off')
    # Plot 2024 (The Present)
    im2 = axes[1].imshow(ndvi_2024, cmap='RdYlGn', vmin=-1, vmax=1)
    axes[1].set_title('2024: Urbanized Catchment (Concrete)', fontsize=14)
    axes[1].axis('off')
    # Add a shared colorbar
    cbar = fig.colorbar(im1, ax=axes.ravel().tolist(), fraction=0.02, pad=0.04)
    cbar.set_label('NDVI (Vegetation Index)', fontsize=12)

    plt.savefig(os.path.join(FIGURES_DIR, 'destr_evi'))
    print(f"Evidence of destruction saved at {os.path.join(FIGURES_DIR, 'destr_evi')}.")






if __name__ == "__main__":
    data = gen_synth_data_band()
    ndvi_2014, ndvi_2024, percent_loss = calc_per_loss(data)
    gen_destr_evi(ndvi_2014, ndvi_2024, percent_loss)
    print("Mission complete.")
