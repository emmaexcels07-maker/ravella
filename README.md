# Ravella Render Site

This repo is ready to deploy as a Render Static Site.

## Deploy on Render

1. Push this folder to GitHub, GitLab, or Bitbucket.
2. In Render, create a new Static Site from the repo.
3. Use these settings if Render asks:
   - Build Command: leave blank
   - Publish Directory: `public`
4. Alternatively, create a Blueprint from `render.yaml`.

The site entry point is `public/index.html`, and the downloadable brochure is `public/Ravella_Website_with_Images.pdf`.

## Generate the brochure PDF

Install dependencies:

```bash
pip install -r requirements.txt
```

Build the brochure into the public folder:

```bash
python generate_ravella_pdf.py
```

Or run the wrapper:

```bash
python run_gen.py
```
