# S4 Interiors

This Streamlit app displays the original English draft. Its three sample images, styles and scripts are embedded in the HTML. WhatsApp is disabled and the enquiry preview stays in the browser.

## Run locally

From the extracted project directory, run the following in a Python environment.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

For an offline preview without Python, open S4-Interiors-English.html directly in a browser.

## Streamlit Community Cloud

When ready, place the extracted files together at the GitHub repository root. Keep the HTML filename and capitalization intact. The included .gitattributes prevents Git from changing line endings in the HTML.

In Streamlit Community Cloud, select the repository and branch and use `app.py` as the main file. No secrets or separate image folders are required. Review the draft, placeholders and sharing settings before deploying.
