# Dataset methodology

A fixed seed generates 6,000 synthetic records. ETo is sampled from 1–8 mm/day; soil moisture 0–100%; temperature 10–45°C; humidity 10–100%; rainfall 0–30 mm/day. Target ETc is Kc × ETo using crop/stage coefficient assumptions in `data/crop_coefficients.csv`. These are not observed farm records and require locally appropriate agronomic validation.
