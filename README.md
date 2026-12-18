# After-Dark Coffee Vanilla

[![make.fun competition](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/nonicon/AfterDarkCoffeeVanilla/rank.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/nonicon/AfterDarkCoffeeVanilla/reward.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by the publicly known notes of
Black Opium: black coffee and vanilla over jasmine and orange blossom,
lifted by pear and pink pepper, grounded with patchouli and cedarwood.

`main.py` is a standard-library-only Python program. It writes the
recipe - a 30.00 g batch with grams per ingredient, simple mixing
steps, a three-week maceration, and patch-test safety notes - to
`entry.txt` in the output directory (`OUTPUT_DIR`, default `/output`).
The text is at most 1000 characters, as the competition gate requires.

Run it with:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
