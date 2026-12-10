"""Run from the repository root with an Internet connection; caches source logo images."""
from urllib.request import urlretrieve
from pathlib import Path
assets=Path(__file__).parent / "assets"
assets.mkdir(exist_ok=True)
for name,url in {'miciu-aei-source.png': 'https://ciqus.usc.gal/sites/default/files/proyectos/logo_proyectosconsolidacion_2024_800_800_1.png', 'csic-itefi-source.png': 'https://www.aend.org/images/logos.png', 'fisicas-ucm.jpg': 'https://upload.wikimedia.org/wikipedia/commons/a/a0/Logo_de_la_Facultad_de_Ciencias_F%C3%ADsicas_de_la_UCM.jpg', 'ucm-source.jpg': 'https://www.ucm.es/data/cont/docs/3-2017-02-14-Sin%20t%C3%ADtulo-1.jpg'}.items():
    urlretrieve(url,assets/name)
    print(name)
