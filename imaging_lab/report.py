def render(rows: list) -> str:
    lines = ["Synthetic patch review. Not for clinical use.", ""]
    for row in rows:
        features = row["features"]
        lines.append(
            f"{row['study_id']} score={row['score']:.3f} bucket={row['label']} mean={features['mean']:.3f}"
        )
    return "\n".join(lines) + "\n"
