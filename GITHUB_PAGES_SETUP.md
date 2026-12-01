# BAFO GitHub Pages launch checklist

## Repository structure

- Repository: `KoenaConceptsPTYLTD/Bafo`
- Branch: `main`
- Keep `index.html` at the repository root.
- Keep all ten production PNG files in `assets/`; image references in the page use this folder.
- Deployment workflow: `.github/workflows/deploy.yml`
- Validation script: `scripts/validate_site.py`

## Enable and verify Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Open **Actions** and check that both the validation/build and deployment jobs pass.
4. Open the URL reported in the `github-pages` environment. The expected project URL is https://koenaconceptsptyltd.github.io/Bafo/.
5. Test the homepage, all images, navigation, mobile layout and contact section in a private/logged-out browser session.

## Continuous deployment

A push to `main` automatically starts the workflow. The workflow validates local links and PNG files, builds a clean website artifact, and publishes it using the official GitHub Pages Actions. It can also be run manually from **Actions → Validate and deploy BAFO website to GitHub Pages → Run workflow**.

## Before public launch

- Obtain BAFO's approved WhatsApp contact number and add it to the page before expecting its WhatsApp buttons to open a conversation.
- Confirm all public copy and organisation particulars with BAFO.
- Banking details are intentionally not published until BAFO has approved public release.
- Publish a suitable POPIA privacy notice before collecting personal information online.
- The march hero is AI-generated illustrative campaign artwork, not a photograph of an actual BAFO march.
- Do not configure a custom domain until it is registered and connected.

See `CONTENT-REVIEW.md`, `MEDIA-RESEARCH.md`, `ASSET-SOURCES.md` and `LICENSE.txt` for supporting notes.
