# Train vs Car vs Plane: CO₂ Travel Calculator

Compare the carbon footprint of travelling between UK cities by train, car or plane.

**Try it live:** [Open the app](https://co2-travel-calculator.streamlit.app/)

![Screenshot of the app](screenshot.png)

## What it does
Pick two UK cities and the app shows the estimated CO₂ for one person making
that journey by each mode, with a chart and how much the train saves.
For London → Edinburgh, the train produces about 84% less CO₂ than flying.

## How it works
1. **Distance:** the straight-line ("great-circle") distance between the cities,
   calculated with the haversine formula from their latitude and longitude.
2. **Real route length:** train and car routes are longer than a straight line,
   so their distance is multiplied by 1.2. Flights use the straight-line distance.
3. **Emissions:** distance × the UK Government emission factor for each mode.

## Data sources and assumptions
- **Emission factors:** UK Government GHG Conversion Factors 2026 (DESNZ).
  - Train: national rail, per passenger-km
  - Car: average car, unknown fuel, assuming one person in the car
  - Plane: domestic flight, average passenger, including radiative forcing
- **Detour factor of 1.2 for train and car:** road routes are typically 1.1–1.5×
  the straight line. London–Edinburgh by rail is 632.7 km against 534 km straight (≈1.19).
- **No extra distance for flights:** the DESNZ flight factor already includes
  an 8% uplift for indirect flight paths, so adding more would double-count.

## Limitations
- One detour factor is used for every route, so some routes will be over- or underestimated.
- The car figure assumes one person. Sharing a car would lower the CO₂ per person a lot.
- City-centre coordinates are used, so travel to and from stations and airports isn't included.

## Run it locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Run the tests
```
pytest
```

## Built with
Python, Streamlit, pytest
