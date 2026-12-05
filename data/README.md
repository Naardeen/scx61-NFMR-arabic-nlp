# Data
- **Dataset:** SANAD (Einea, Elnagar & Al-Debsi, Data in Brief 2019), https://doi.org/10.17632/57zpx667y9
- **Used here:** AlKhaleej subset, 45,500 articles, 7 categories, from the mirror https://huggingface.co/datasets/Mouwiya/SANAD
- **Size:** about 180 MB of text (not committed).
- **Licence:** TODO, check it on the official Mendeley page.
- **Get it:** `bash run.sh up` then `bash data/download.sh`

`sample/sample.csv` as first committed is SYNTHETIC (random keywords) and only tests that the code runs.
Its scores mean nothing. `download.sh` replaces it with 700 real articles; commit that file.
