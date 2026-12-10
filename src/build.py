"""Build Flag Match: inline the data into the template.
Writes ../index.html (GitHub Pages, full document) and ../dist/artifact.html (body-only, for the Claude artifact)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
t = open(os.path.join(here, 'template.html')).read()
data = lambda f: open(os.path.join(here, 'data', f)).read().replace('</', '<\\/')
out = t.replace('/*TOPO*/', data('topo.json')).replace('/*META*/', data('countries.json')).replace('/*FLAGS*/', data('flags.json'))
os.makedirs(os.path.join(root, 'dist'), exist_ok=True)
open(os.path.join(root, 'dist', 'artifact.html'), 'w').write(out)
full = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        + out.replace('<div id="app">', '</head><body>\n<div id="app">', 1) + '\n</body></html>')
open(os.path.join(root, 'index.html'), 'w').write(full)
