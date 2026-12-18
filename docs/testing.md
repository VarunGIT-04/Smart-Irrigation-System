# Verification status

The project was verified on Python 3.14 with its full dependency set and saved ANN artifacts. `python -m compileall -q . -x '\\.venv\\'` completed successfully. The complete automated suite reported **15 passed**; 28 deprecation warnings originated in scikit-fuzzy calls to NumPy and did not fail assertions.

The saved evaluation on 1,200 held-out synthetic records reports MAE 0.00543554 mm/day, RMSE 0.00689070 mm/day and R² 0.99999017. These metrics describe the ANN fit to the formula-generated target ETc = Kc × ETo, not field prediction accuracy.

Integrated service scenarios were executed for Tomato, Rice, Wheat and Maize using the same mid-season inputs. See `Hybrid_Irrigation_Project_Report.docx` for the observed outputs and limitations. Run `python -m ml.data_preprocessing`, `python -m ml.train_ann`, then `pytest -q` to reproduce evaluation and tests.
