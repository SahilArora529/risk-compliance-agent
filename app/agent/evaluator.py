def validate(md_text):
    required = ["Implementation Summary", "Control ID"]
    for r in required:
        if r not in md_text:
            raise ValueError(f"Missing section: {r}")
