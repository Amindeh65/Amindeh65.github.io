# Amin Dehghani, Ph.D. — Academic website

Portable static copy of the original academic website, prepared for GitHub Pages at https://amindeh65.github.io/.

## Preview
Unzip the archive and open index.html in your browser. The site uses local relative paths, HTML, CSS, JavaScript, and images; no server is necessary for basic browsing.

## Deploy
1. Sign in to GitHub as Amindeh65.
2. Create a **public** repository named **Amindeh65.github.io** (do not overwrite an existing repository).
3. Upload the contents of this folder (not the enclosing folder) to the main branch. Keep assets/ and .nojekyll. 
4. In repository Settings > Pages, choose Deploy from a branch, main, / (root), and Save.
5. Wait for GitHub to report a successful deployment. The intended address is https://amindeh65.github.io/.

Review all content and confirm figure reuse permissions before making the repository public. The source figures and attributions were retained from the existing website. In-progress pain biomarkers and decision-making research do not include unpublished study-specific graphics. The published tDCS crossover figure is explicitly identified as a related study, not the fMRI experiment.

## Edit
Edit the HTML pages directly, or update build.py / research-figures.json / canlab-publications.json and regenerate pages by running Python 3 with ReportLab installed (pip install reportlab; python build.py). The script also recreates the public-facing CV and BibTeX bibliography. Edit assets/style.css for design and assets/site.js for interactive behavior.
