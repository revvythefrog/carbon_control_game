# Sunstripe Carbon Control V7 — Streamlit deployment

This lightweight wrapper embeds the existing validated, self-contained V7 HTML game. Game logic, hourly CFE calculations, portfolio sizing, manual dispatch, weather, incidents and results still run in the player browser. No rewrite, database, API keys or external game assets are required.

## Run locally

Use Python 3.11 or 3.12 (recommended). From this folder:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the URL printed in the terminal. A private player session starts with the portfolio sizing screen and no elapsed time. Reloading the browser resets the game; no server-side game state is saved.

## Deploy on Streamlit Community Cloud

1. Extract the ZIP. Create a GitHub repository you control (prefer private for Sunstripe code); upload the extracted contents, keeping `app.py`, `index.html`, `requirements.txt`, and `.streamlit/config.toml` at the repository root. Do not upload the ZIP instead of the files.
2. Sign in to https://share.streamlit.io/ and connect your GitHub account. Select **Create app**, then the existing repository option.
3. Select your repository and branch (typically `main`); set **Main file path** to `app.py`. In advanced settings choose Python 3.12 if offered. Set an optional subdomain such as `sunstripe-carbon-control` if available.
4. Deploy. Share the generated `.streamlit.app` address with your team. To allow anyone with the link, configure the app's sharing settings as public. Review company approval first. A public app's JavaScript is delivered to visitors; keeping the repository private does not conceal the browser-side engine.
5. Smoke-test the live app: size portfolio, enter control room at 06:00, start the clock, set manual BESS/hydro modes, enable auto-balance, test weather/incident pauses, and confirm that the controls and charts scroll correctly. The wrapper itself does not change CFE calculations.

## Verification

- HTML is byte-for-byte identical to the original V7 ZIP and standalone HTML.
- Wrapper syntax and documented `st.iframe` call verified with a stub. Local Streamlit runtime and hosted browser playback have not been tested in the authoring environment because Streamlit is not installed there.
- Original V7 regression: four complete 30-day missions, 2,880 hourly intervals, exact calculation matches.

Documentation: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app and https://docs.streamlit.io/develop/api-reference/text/st.iframe
