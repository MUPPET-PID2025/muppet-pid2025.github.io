# MUPPET website v5
Static HTML/CSS, no build required. Publish the contents of this folder on GitHub Pages (main / root).

## Institutional graphics
The header uses verified public logo image URLs, with CSS cropping of the combined source images to display the respective marks only. The Ministry/AEI image is from CiQUS (USC); CSIC and ITEFI from AEND; UCM from the university website. The images are NOT bundled because outbound downloads are unavailable in the authoring environment. Run `python fetch-logos.py` with internet access to cache them locally (the website automatically prefers the local copies). For final publication, replace with official standalone assets and check branding requirements, especially the associated ESF+ doctoral award.

## Scientific illustrations
All SVG illustrations are original schematic diagrams, not experimental or simulated data. No background figures from previous papers are included.

Faculty of Physics emblem: Merkun6, Wikimedia Commons, CC BY-SA 4.0, unmodified. https://commons.wikimedia.org/wiki/File:Logo_de_la_Facultad_de_Ciencias_F%C3%ADsicas_de_la_UCM.jpg . Remote image, cached by fetch-logos.py.
