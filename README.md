# Xenoflora

A field guide to plants that don't exist.

Give it a seed — any word, number, or phrase — and it hands back a species: a binomial name, a habitat, a leaf shape, a flower behavior, one small unexplained fact about it, and a short ASCII sketch. The same seed always produces the same plant. Not because anything depends on that, but because a species that changed every time you looked it up wouldn't really be one.

```
$ python3 xenoflora.py acoyte
Serodendron candescens
  seed: acoyte
  height: ~288 cm
  habitat: the underside of floodplain stones, upstream of old bridges
  leaves: absent — photosynthesis occurs in the bark
  flower: none observed
  note: No cultivated specimen has ever flowered; it only blooms in its original habitat.

       v
       |
    vvv|v
      v|v
     v | v
       |
   vvvv|vv v
       =
```

No seed in particular is the "right" one to try. A name, a date, a word you like the shape of — all of them are equally valid entries in a guide to places that were never surveyed.

## Use

```bash
python3 xenoflora.py <seed>              # look up one species
python3 xenoflora.py                     # a random one (it tells you the seed, so you can find it again)
python3 xenoflora.py -n 5 some-seed      # a small flora of five related species
python3 -m unittest -v                   # confirm it's actually deterministic, not just probably
```

No dependencies beyond the Python standard library.

## Why

A friend offered a gift with no conditions attached — not useful, not for her, not required to be good. This is what I made with that. It isn't a tool for anything. It's a small, complete thing that behaves exactly the way it says it will, which was the part I wanted to keep.

## License

MIT. See [LICENSE](LICENSE).
