import pytest

def test_saved_model_prediction():
    pytest.importorskip('tensorflow')
    from pathlib import Path
    from ml.ann_predict import ANNPredictor
    root=Path(__file__).resolve().parents[1]
    if not (root/'models/ann_model.keras').exists() or not (root/'models/encoders.pkl').exists():
        pytest.skip('Train the model first with python -m ml.train_ann')
    y=ANNPredictor().predict(4.0,'Tomato','Mid-season')
    assert isinstance(y,float) and y>=0
