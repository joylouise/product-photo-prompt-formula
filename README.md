# The Product Photo Prompt Formula

[![The Product Photo Prompt Formula](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/joylouise/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/joylouise/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the make.fun bounty "The Product Photo Prompt Formula": one reusable
fill-in AI image prompt formula, plus one filled example, that turns any small
product into a studio-quality e-commerce photo.

Every photographic decision is a labelled slot with a locked default —
product, background, camera angle, lens, lighting and style — so a seller
swaps only the bracketed words (or keeps the defaults) and pastes the result
into an image tool. The example resolves the same slots for a matte sage
ceramic mug.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the formula and example (757 characters, 112 words) to
`/output/entry.txt`. No dependencies, no network, deterministic output.

## License

MIT — see [LICENSE](LICENSE).
