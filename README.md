# Diagnostic Expert System

A small rule-based expert system that suggests likely illnesses from a set
of symptoms, built for a Knowledge Representation course. The medical knowledge sits in `data/knowledge_base.json`, separate from the code.

```
disease-expert-system/
├── index.html                # the page + the reasoning, in plain JS
├── app.py                    # tiny local server (standard library, no Flask)
├── build_knowledge_base.py   # rebuilds the knowledge base from the dataset
├── requirements.txt          # only pandas, only for the build step
└── data/
    ├── training.csv          # the raw dataset
    └── knowledge_base.json   # the knowledge the page actually uses get from training.csv
```

## Run it on your computer locally

```bash
python app.py or  python3 app.py
```

It starts a local server and opens the page in your browser at
`http://localhost:8000`. Leave that window open while you use it; press
Ctrl+C to stop.

> Note: don't just double-click `index.html`. A page opened as a local
> file isn't allowed to load its data file, so it would look empty.
> `app.py` serves it properly.



## Rebuild the knowledge base (optional)

If you edit the dataset and want to regenerate `knowledge_base.json`:

```bash
pip install -r requirements.txt
python build_knowledge_base.py
```

## How the reasoning works

For each disease the engine asks: of all the symptoms that usually go with
it, how many did the patient report? That fraction is the confidence, and
the matched symptoms are shown so the result can explain itself — which is
the point of an expert system.

---

**Educational demo only — not medical advice.**
