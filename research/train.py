"""Reproducible synthetic benchmark; not a validated atmospheric retrieval."""
import json
from pathlib import Path
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from joblib import dump

ROOT = Path(__file__).resolve().parents[1]
WAVE = np.linspace(.5, 5.5, 301)
BANDS = [[1.4,1.9,2.8],[4.3],[3.3],[4.05],[.76,1.27]]
NAMES = ["H2O","CO2","CH4","SO2","O2"]

def simulate(rng, n):
    labels = rng.integers(0, 2, (n, 5))
    spectra = []
    for row in labels:
        tau = np.zeros_like(WAVE)
        for present, bands in zip(row, BANDS):
            if present:
                for center in bands:
                    tau += rng.uniform(.1, 2)*np.exp(-.5*((WAVE-center)/rng.uniform(.04,.2))**2)
        # Effective height in an isothermal hydrostatic atmosphere.
        # Gaussian opacity proxies, not molecular line-list opacities.
        height = rng.uniform(100, 800)*np.log1p(tau)
        radius = rng.uniform(40000, 90000)
        star = rng.uniform(500000, 900000)
        depth = ((radius+height)/star)**2
        depth += rng.normal(0, rng.uniform(1e-6, 3e-5), WAVE.size)
        spectra.append(depth-np.median(depth))
    return np.array(spectra), labels

def main():
    x,y = simulate(np.random.default_rng(42), 5000)
    a,b,c,d = train_test_split(x,y,test_size=.25,random_state=42)
    model = RandomForestClassifier(n_estimators=150,random_state=42,n_jobs=-1)
    model.fit(a,c)
    report = classification_report(d,model.predict(b),target_names=NAMES,output_dict=True,zero_division=0)
    out = ROOT/"models"
    out.mkdir(exist_ok=True)
    dump(model,out/"synthetic_forest.joblib")
    (out/"metrics.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

if __name__ == "__main__":
    main()
