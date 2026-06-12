import csv
from pathlib import Path

TEMPLATE = """## {umbrella_id} – {rule_name}

### Core Rule (1-sentence)
{core_rule}

### Issue Spotting Frame
{issue_spotting}

### Practical Application (How to Use This Rule on the MBE)
{practical_application}

### Exam Traps (Ghosts vs Vitamins)
{exam_traps}

### Wrong-Answer Patterns
{wrong_answer_patterns}

### Memory Hook
{memory_hook}

### Analysis (Step-by-Step Reasoning)
{analysis}

### Audio Script (Short)
{audio_short}

### Audio Script (Long)
{audio_long}

### Flowchart
{flowchart}

### Cartoon Idea
{cartoon}

### Video Script Notes
{video_notes}
"""

def main():
    root = Path(__file__).parent
    csv_path = root / "mbe_rules.csv"
    content_root = root / "content"

    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            subject = (row.get("Subject") or "").lower().replace(" ", "")
            filename = row.get("Filename") or ""
            if not subject or not filename:
                print("Skipping row with missing Subject or Filename:", row)
                continue

            md_text = TEMPLATE.format(
                umbrella_id=row.get("Umbrella ID", ""),
                rule_name=row.get("Rule Name", ""),
                core_rule=row.get("Core Rule (1-sentence)", ""),
                issue_spotting=row.get("Issue Spotting", ""),
                practical_application=row.get("Practical Application", ""),
                exam_traps=row.get("Exam Traps", ""),
                wrong_answer_patterns=row.get("Wrong answer patterns", ""),
                memory_hook=row.get("Memory Hook", ""),
                analysis=row.get("Analysis (Step-by-Step Reasoning)", ""),
                audio_short=row.get("Audio Script Short", ""),
                audio_long=row.get("Audio Script Long", ""),
                flowchart=row.get("Flowchart", ""),
                cartoon=row.get("Cartoon/Illustration", ""),
                video_notes=row.get("Video Script Notes", ""),
            )

            target_dir = content_root / subject
            target_dir.mkdir(parents=True, exist_ok=True)
            target_path = target_dir / filename

            print(f"Writing {target_path}...")
            target_path.write_text(md_text, encoding="utf-8")

if __name__ == "__main__":
    main()
