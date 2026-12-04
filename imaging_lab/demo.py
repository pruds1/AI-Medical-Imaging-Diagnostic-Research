from imaging_lab.pipeline import score_study

def main():
    for study_id, seed in (("study-a", 11), ("study-b", 42), ("study-c", 90)):
        row = score_study(study_id, seed)
        print(row["study_id"], round(row["score"], 3), row["label"])

if __name__ == "__main__":
    main()
