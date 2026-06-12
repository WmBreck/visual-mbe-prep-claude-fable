# S0 Authority Corpus

Generate the local authority corpus with Python 3 stdlib only:

```sh
python3 -m pipeline.authority_fetch extract
python3 -m pipeline.authority_fetch fetch
python3 -m pipeline.tests.test_authority_corpus
```

`extract` scans `pipeline/samples/*.json` and `pipeline/out/**/*.json`.
`fetch` stores isolated operative rule/statute text and a coverage manifest.
The Constitution Congress page may reject non-browser clients; in that case the
fetcher transparently uses the official National Archives Bill of Rights
transcript for Amendment VII.

If outbound network access is unavailable, run `fetch` later from a networked
machine. Do not create placeholder authority records.
