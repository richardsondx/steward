# Steward website

The [site](https://steward.nshipyard.com/) is a static companion to the link-and-goal workflow. The prompt builder works in the browser without a server API, account or repository connection. The practice exercise uses the [Trailhead example](../docs/demo.md).

## Run locally

From the repository root, build the same Nginx image used in production. The Dockerfile copies the original owl banner directly from the repository.

```sh
docker build -t steward-site .
docker run --rm -p 127.0.0.1:8080:80 steward-site
```

Open [the local site](http://127.0.0.1:8080). In another terminal, with Google Chrome and the Python Playwright package installed, run the browser checks.

```sh
python3 website/tests/browser.py http://127.0.0.1:8080
```

The checks compare the default prompt against the README, exercise custom goals and clipboard output, select all three sample answers and check for horizontal overflow at five widths. Keep the prompt in `public/site.js` synchronized with the README.

The Manrope and IBM Plex fonts are self-hosted. Their licenses are in [public/fonts](public/fonts/).
