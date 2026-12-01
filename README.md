# BAFO Helping Community NPC website

This repository contains the static website for BAFO Helping Community NPC.

## Repository and website

- Repository: https://github.com/KoenaConceptsPTYLTD/Bafo
- Default branch: `main`
- Homepage source: `index.html` at the repository root
- Image assets: `assets/*.png`
- Expected GitHub Pages address: https://koenaconceptsptyltd.github.io/Bafo/

The exact published URL shown in the GitHub Pages deployment environment is authoritative. Test the page and images after every first deployment before sharing the address publicly.

## Deployment

The workflow at `.github/workflows/deploy.yml` runs on pushes to `main` and can also be started manually. It:

1. Checks out the repository.
2. Runs `python scripts/validate_site.py` to check HTML references and local assets.
3. Builds a clean Pages artifact containing `index.html`, `assets/` and `.nojekyll`.
4. Deploys the artifact using GitHub Pages Actions.

In **Settings → Pages**, select **GitHub Actions** as the publishing source. Then check the **Actions** tab for a successful validation/build job and deployment job.

## Local testing

From the repository root:

```bash
python scripts/validate_site.py
python -m http.server 8000
```

Open http://localhost:8000 in a browser.

## Pre-launch checks

- BAFO's confirmed WhatsApp number has not been supplied for the website. The WhatsApp call-to-action therefore displays a setup message rather than opening an unverified number.
- Banking details are intentionally not published until BAFO approves public release. Donors are directed to contact BAFO for verified payment information.
- The chairperson's name is omitted pending confirmation of spelling.
- Confirm the public copy, registration details, address, contact details and media references with BAFO before launch.
- Publish a suitable POPIA privacy notice before collecting personal information online.
- The hero march scene is AI-generated campaign artwork and is disclosed as an illustration, not as documentary evidence of an actual march. Other illustrative images and logo artwork should be approved by BAFO before being described as official documentary material.
- Do not add a custom-domain `CNAME` until a domain is registered and connected.

See `CONTENT-REVIEW.md`, `MEDIA-RESEARCH.md`, `ASSET-SOURCES.md` and `LICENSE.txt` for content, media and licensing notes.
