# GitHub Pages launch checklist

## Account
- Authenticated GitHub account observed during setup: `KoenaConceptsPTYLTD`.
- No existing repositories were visible in the connected account at setup time.

## Repository
- Create a new **public, empty** repository named `bafo-helping-community`. Do not initialise it with a README, `.gitignore` or licence.
- Extract the package and run `scripts/first-push.ps1` from PowerShell in the package root. This creates the local `main` branch and pushes the source and assets to GitHub.

## Pages
- In Settings → Pages, select **GitHub Actions** as the publishing source.
- Check the Actions tab. The workflow must show green checks for both validation/build and deployment.
- Open the URL reported by the `github-pages` environment. Expected URL: `https://koenaconceptsptyltd.github.io/bafo-helping-community/`.
- Verify the homepage, PNG images, mobile layout, internal links, and contact section from a logged-out/private browser session.

## CI/CD
- Push to `main` triggers deployment automatically.
- Manual re-run: Actions → Validate and deploy BAFO website to GitHub Pages → Run workflow.

## After successful validation
- Save the exact live URL and test date.
- Ask Free For Charity to confirm whether a South African NPC is eligible. Their published eligibility currently specifies US-based organisations and IRS 501(c)(3) / pre-501(c)(3) status; BAFO should not submit as eligible without written confirmation.
- Only after a domain is registered, add the exact hostname as `CNAME`, set a custom domain in Settings → Pages, configure DNS, and enable HTTPS.
