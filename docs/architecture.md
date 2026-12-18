# Architecture

Browser form → Flask route validation → prediction service → saved Keras model (ETc) → scikit-fuzzy Mamdani inference → water/comparison services → parameterized SQLite history → dashboard charts.

The dataset generator is deterministic. The Keras feature pipeline is persisted separately and loaded for inference.
