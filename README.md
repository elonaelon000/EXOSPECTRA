<div align="center">

<img src="assets/readme/observatory.svg" alt="EXOSPECTRA — Every planet has a secret" width="100%">

**An independent, open-source journey into the chemistry of distant worlds.**

[Enter the observatory](https://elonaelon000.github.io/EXOSPECTRA/) · [Research sources](#the-science) · [Development roadmap](#roadmap)

</div>

---

## Beyond what we can see

We cannot travel to the distant worlds we study. Yet the light that reaches our telescopes carries clues about their atmospheres.

EXOSPECTRA began with a question: **what are other planets made of, and how can we discover that from light alone?**

The project brings together astronomy, chemistry, data science and machine learning to make atmospheric spectroscopy accessible to people outside the scientific community. Rather than simply displaying scientific findings, we want visitors to explore the evidence, experiment with hypothetical atmospheres and understand how discoveries are made.

## Inside the observatory

| Experience | What you can explore |
| :--- | :--- |
| **01 / Explore distant worlds** | Real exoplanets and published atmospheric evidence, beginning with WASP-39 b. |
| **02 / Decode the light** | Molecular absorption bands and the science behind transmission spectra. |
| **03 / Inside the telescope** | The journey of starlight through a planetary atmosphere to JWST. |
| **04 / Atmosphere laboratory** | Change molecular feature strengths and noise in an interactive educational simulation. |

<img src="assets/readme/spectrum.svg" alt="Illustrative transmission spectrum with labeled molecular bands" width="100%">

*Original educational illustration. Synthetic absorption bands, not measured JWST data.*

## The science

Our first target is **WASP-39 b**, a hot gas giant whose atmosphere has been investigated using the James Webb Space Telescope. During a transit, molecules absorb light at characteristic wavelengths, producing spectral features that scientists can use to investigate atmospheric chemistry.

The research will begin with published numerical spectra, measurement uncertainties and metadata. We plan to compare weighted template fitting with machine learning on independently generated simulated spectra, then assess performance on real observations where appropriate.

| Source | Purpose |
| :--- | :--- |
| [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) | Planetary properties and spectra |
| [WASP-39 b research archive](https://zenodo.org/records/7388032) | Published research data |
| [MAST](https://mast.stsci.edu/) | Telescope observations |
| [Planetary Spectrum Generator](https://psg.gsfc.nasa.gov/) | Physically grounded spectral modeling |

## Interactive experiences

The observatory now includes a moving starfield, animated planetary artwork, five selectable worlds, molecular signature plots, a photon animation and a five-molecule synthetic laboratory. Visitors can export spectra as CSV, explore illustrative alien skies, listen to spectral sonification, calculate light-travel time, solve a mystery spectrum and save a personalized discovery card.

The browser laboratory includes bounded coordinate-descent template fitting. It is an educational inverse problem using the same simplified templates as the simulator, not independent validation or a trained ML model.

## Run locally

```bash
git clone https://github.com/elonaelon000/EXOSPECTRA.git
cd EXOSPECTRA
python3 -m http.server 8000
```

Open http://localhost:8000 in your browser. No backend or API key is required for the interactive preview.

## Engineering

The current observatory is a static HTML, CSS and JavaScript observatory preview designed for GitHub Pages. Python is used for the research workflow; NumPy, Pandas, SciPy and scikit-learn are planned for analysis and modeling.

```text
EXOSPECTRA/
├── assets/\n│   ├── observatory.css    Visual design and animation\n│   ├── observatory.js     Interactive experiences\n│   └── readme/            Original visual artwork
├── research/
│   └── download_prism.py   Data acquisition script
├── index.html              Observatory prototype
├── README.md
└── LICENSE
```

## Roadmap

- [x] Establish the observatory and research objectives
- [x] Implement an educational interactive spectrum simulator
- [x] Add the initial data acquisition script
- [ ] Audit and analyze published numerical spectra
- [ ] Validate physical simulation and ML baselines
- [ ] Expand the planetary explorer and telescope experience
- [ ] If aliens discovered Earth — reverse the observer's perspective
- [ ] Cosmic time machine — explore the history carried by light
- [ ] Mystery planet challenge — investigate an unknown spectrum
- [ ] Alien skies, spectral sonification and shareable discovery cards

## Scientific integrity

This is an early development project, not a validated atmospheric retrieval tool. The current simulator uses simplified absorption curves and arbitrary feature strengths, not physical gas concentrations. No trained ML model or original detection results are available yet. Published findings, simulated observations and future model predictions will be clearly distinguished.

## License & credits

Created by [Elona Tarja](https://github.com/elonaelon000). Original project code is released under the MIT license. External scientific data and imagery retain their respective licenses and attribution requirements. EXOSPECTRA is independent and is not affiliated with NASA.

---

<div align="center">

*Every planet has a secret. Light is how we discover it.*

</div>
