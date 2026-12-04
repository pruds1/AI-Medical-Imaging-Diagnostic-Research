from imaging_lab.features import summarize
from imaging_lab.synthetic import patch

def score_study(study_id: str, seed: int) -> dict:
    features = summarize(patch(seed))
    score = 0.5 * features["mean"] + 0.3 * features["variance"] + 0.2 * features["bright_fraction"]
    label = "review" if score > 0.45 else "archive"
    return {"study_id": study_id, "features": features, "score": score, "label": label}
