# BAFO Helping Community NPC — GitHub Pages website

This repository contains BAFO's static HTML website and local PNG assets. GitHub Actions validates the site and deploys it to GitHub Pages whenever a commit is pushed to `main`.

## Repository setup

Recommended repository name: `bafo-helping-community`

Recommended owner: `KoenaConceptsPTYLTD` (the authenticated GitHub account currently connected for this setup). For long-term ownership, BAFO should ideally use an account or GitHub organisation controlled by the NPC itself; no BAFO organisation was visible in the connected GitHub account when this package was prepared.

Create the repository as **Public** (GitHub Free supports Pages for public repositories). Leave it empty: do not initialise it with a README, `.gitignore` or licence. Extract this package and run the included first-push script. The website `index.html` must end up at the repository root, not inside an extra nested folder.

## Enable GitHub Pages

1. Open the repository on GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions**.
4. Commit/push the website files to `main` (or select **Actions → Validate and deploy BAFO website to GitHub Pages → Run workflow**).
5. Wait for both jobs to complete successfully.

Expected project-site URL, if the repository name and owner are as recommended:

`https://koenaconceptsptyltd.github.io/bafo-helping-community/`

GitHub's actual deployment URL shown in the `github-pages` environment is authoritative. Do not give Free For Charity a guessed URL; submit the working, validated URL after it has opened successfully in a browser.

## Continuous deployment

Workflow: `.github/workflows/deploy.yml`

- Runs on every push to `main` and on manual dispatch.
- Validates the static HTML and local references with `scripts/validate_site.py`.
- Builds a clean `_site/` artifact containing only `index.html`, `assets/` and `.nojekyll`.
- Deploys that artifact using the official GitHub Pages Actions.

No Node.js, npm, bundler, database or server is required.

## Local validation

From the repository root:

```bash
python3 scripts/validate_site.py
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## Important pre-launch configuration

- Add BAFO's confirmed WhatsApp number to `BAFO_WHATSAPP_NUMBER` in `index.html`. Without it the WhatsApp CTA intentionally shows a setup message and does not open a conversation.
- Confirm the chairperson's name spelling, CIPC registration particulars, address and bank details against source documents.
- Obtain BAFO's approval of all copy and public contact/banking details.
- Publish a full POPIA privacy notice before collecting personal information through any online form or channel. The current site advises visitors not to send identity numbers, sensitive documents or children's sensitive information in an initial WhatsApp message.
- The hero march scene is AI-generated and labelled as an illustration, not as a photograph of an actual BAFO march. Other local illustrations/logo art are provisional, not approved documentary assets.
- Do not add a custom-domain `CNAME`, canonical URL or absolute production Open Graph URL until a domain is actually registered and connected.

## Free For Charity domain eligibility

Free For Charity's current public eligibility pages specify organisations based in the United States (including US territories), with IRS 501(c)(3) or qualifying pre-501(c)(3) status. BAFO is a South African NPC, so do not assume it qualifies for the programme's free `.org` domain. Obtain written confirmation from Free For Charity before relying on that offer.

## Source/licensing

See `LICENSE.txt`, `ASSET-SOURCES.md`, `CONTENT-REVIEW.md` and `MEDIA-RESEARCH.md`. The upstream Clearwater template's MIT notice is retained. Third-party photos should not be added without confirming reuse rights and obtaining consent where people are identifiable, especially children and vulnerable beneficiaries.

## First push from a Windows computer

1. Create the empty public repository at <https://github.com/new> with the name `bafo-helping-community`. Do **not** initialise it with a README, `.gitignore` or licence.
2. Install Git for Windows.
3. Extract this ZIP. Open PowerShell in the extracted `BAFO_GitHub_Pages_Repo` folder and run:

```powershell
.\scripts\first-push.ps1
```

The script initialises the local `main` branch, commits all website files (including the PNG assets and Pages workflow), and pushes to the new GitHub repository. Git Credential Manager should open the normal GitHub sign-in flow. The script does not store or ask you to paste a GitHub personal access token.

If you prefer GitHub Desktop, create the empty repository, clone it, copy the extracted package contents into the clone (including the hidden `.github` directory), commit, and push.
