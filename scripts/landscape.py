"""Editable research landscape for light and dark GitHub themes."""
from xml.sax.saxutils import escape


def landscape(db):
    height = 145 + len(db.topics) * 47 + 46
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="{height}" viewBox="0 0 1120 {height}" role="img" aria-labelledby="title desc">',
           '<title id="title">From biological data to an evaluation split</title>',
           '<desc id="desc">One example prediction and unit to hold out per field. See the task guides for alternative protocols.</desc>',
           f'<rect width="1120" height="{height}" rx="18" fill="#102c3a"/>',
           '<g font-family="Inter,Arial,sans-serif">']

    def label(x, y, value, color="#eaf4f5", size=18, weight=400):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>')

    label(34, 48, "What should the model generalize to?", "#ffffff", 30, 700)
    label(35, 79, "One example per field. Choose the holdout unit before you compare models.", "#bcd5de", 18)
    for pos, name in [(35, "FIELD"), (271, "INPUT"), (568, "PREDICTION"), (875, "HOLD OUT")]:
        label(pos, 123, name, "#80e2c9", 16, 700)
    short = {"dna": "Genomics", "rna": "RNA", "cell": "Single cells", "drug": "Drug discovery",
             "network": "Networks", "image": "Imaging", "llm": "Language models", "ms": "Mass spectra"}
    for i, topic in enumerate(db.topics):
        y = 142 + i * 47
        r = db.route[topic.id]
        if i % 2 == 0:
            out.append(f'<rect x="18" y="{y}" width="1084" height="46" rx="6" fill="#193c4c"/>')
        label(35, y+30, f"{i+1:02}", "#80e2c9", 16, 600)
        label(76, y+30, short.get(topic.id, topic.title), "#ffffff", 18, 600)
        label(271, y+30, r.input)
        out.append(f'<path d="M518 {y+23}h20m-6 -6l6 6 -6 6" stroke="#80e2c9" stroke-width="2" fill="none"/>')
        label(568, y+30, r.prediction)
        label(875, y+30, r.holdout, "#ffce91")
    out.append('</g></svg>')
    return "\n".join(out)
