"""Analyze a published spectrum after explicit column and unit mapping."""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--wave", required=True)
    p.add_argument("--depth", required=True)
    p.add_argument("--error", required=True)
    p.add_argument("--depth-unit", choices=["fraction","percent","ppm"], required=True)
    a = p.parse_args()
    data = pd.read_csv(a.csv)[[a.wave,a.depth,a.error]].apply(pd.to_numeric,errors="coerce")
    data.columns = ["wavelength_um","depth","uncertainty"]
    data = data.replace([np.inf,-np.inf],np.nan).dropna()
    data = data[(data.wavelength_um>0)&(data.uncertainty>0)].sort_values("wavelength_um")
    if data.empty:
        raise ValueError("No valid observations")
    factor = {"fraction":1e6,"percent":1e4,"ppm":1}[a.depth_unit]
    data[["depth","uncertainty"]] *= factor
    out = Path("results")
    out.mkdir(exist_ok=True)
    data.to_csv(out/"observed_spectrum_ppm.csv",index=False)
    print(data.describe())
    plt.errorbar(data.wavelength_um,data.depth,yerr=data.uncertainty,fmt=".",alpha=.7)
    plt.xlabel("Wavelength (micrometers)")
    plt.ylabel("Transit depth (ppm)")
    plt.savefig(out/"observed_spectrum.png",dpi=180,bbox_inches="tight")

if __name__ == "__main__":
    main()
