# How the pictures are made

Everything in `assets` is drawn by these scripts, pixel by pixel. To change a sign, a color or an animation, edit the script and run it again:

```sh
pip install -r requirements.txt
python hero.py     # the city
python cards.py    # the project scenes
python signs.py    # headings, buttons and the footer
python card.py     # the player card and the badges
python stats.py --offline   # the stats, from the last saved numbers
```

`px.py` holds the palette and the drawing helpers. The fonts are Jersey and Tiny5, both under the SIL Open Font License.
