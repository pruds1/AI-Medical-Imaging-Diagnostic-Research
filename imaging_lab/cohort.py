from imaging_lab.pipeline import score_study

def score_cohort(studies: list) -> list:
    """studies is a list of (study_id, seed) pairs. Seeds build synthetic patches only."""
    return [score_study(study_id, seed) for study_id, seed in studies]

def counts(rows: list) -> dict:
    labels = {}
    for row in rows:
        labels[row["label"]] = labels.get(row["label"], 0) + 1
    return labels
