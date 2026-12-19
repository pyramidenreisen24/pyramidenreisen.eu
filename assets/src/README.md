# JavaScript sources

The files in this folder are the readable sources. The site loads the minified
copies in `assets/`, not these.

Build them with terser (any recent version):

    npx -y terser@5 assets/src/consent.js -c -m -o assets/consent.js
    npx -y terser@5 assets/src/trip-slideshow.js -c -m -o assets/trip-slideshow.js

Edit the source here, run the two commands, then bump the `?v=` query on the
script tags in the pages that load them, so browsers pick up the new file.
The minified output is committed; do not hand-edit it.

Both scripts are loaded with `defer` on every page, so neither blocks rendering.
