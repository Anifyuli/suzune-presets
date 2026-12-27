# Suzune presets

Speaker presets for laptops, ready for [Suzune Simpletune](https://github.com/Anifyuli/suzune). 70 laptops from ASUS, Dell and Lenovo so far.

They are plain Equalizer APO / AutoEQ text files, so other equalizers that read those can use them too.

## Use one

**In Suzune 0.5.0 or newer:** open **Presets → Laptop speakers**. Your laptop is recognized; pick a preset and it plays. Or by hand:

1. Find your laptop below and download a preset. **Balanced** is the one to try first; **Detailed** brings out voices, **Warm** softens the treble.
2. Unplug your headphones, so the preset goes to the speakers.
3. In Suzune, open **Presets → Import file…**, or run `suzune import "ThinkPad T480 Balanced.txt"`.

To take all of them for one laptop, copy its files to `~/.local/share/Suzune/Simpletune/presets/` (Flatpak: `~/.var/app/io.github.anifyuli.suzune/data/Suzune/Simpletune/presets/`).

These are for the **built-in speakers only**, not for headphones. For those, use **Search AutoEQ** in Suzune.

**Quieter than before?** That is expected: the preamp makes room for the parts that are raised. Turn the volume up. If that isn't enough, turn on **Soft clip** in Suzune's settings and raise the preamp by up to 4 dB. Start at a moderate volume.

## Is it my laptop?

The same name can hide different speakers, so check the codec ID:

```sh
grep -h "Subsystem Id" /proc/asound/card*/codec*
```

`0x17aa5092` is `17aa:5092` in the tables. A laptop with several codecs lists several; one of them has to match.

## Laptops

### ThinkPad

| Laptop | Codec ID | Model matched by |
|---|---|---|
| [ThinkPad E14 Gen 2 AMD](ThinkPad/ThinkPad%20E14%20Gen%202%20AMD) | `17aa:507f` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/25) |
| [ThinkPad L14 Gen 6 AMD](ThinkPad/ThinkPad%20L14%20Gen%206%20AMD) | `17aa:50ff` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/61) |
| [ThinkPad L15 Gen 2 AMD](ThinkPad/ThinkPad%20L15%20Gen%202%20AMD) | `17aa:5092` | the maker of this repository |
| [ThinkPad P1 Gen 3](ThinkPad/ThinkPad%20P1%20Gen%203) | `17aa:22c1` | Linux or coreboot source |
| [ThinkPad T14 Gen 1](ThinkPad/ThinkPad%20T14%20Gen%201) | `17aa:22b1` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/86) |
| [ThinkPad T14 Gen 1 AMD](ThinkPad/ThinkPad%20T14%20Gen%201%20AMD) | `17aa:5081` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/45) |
| [ThinkPad T14 Gen 2 AMD](ThinkPad/ThinkPad%20T14%20Gen%202%20AMD) | `17aa:5094` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/80) |
| [ThinkPad T14 Gen 2 Intel](ThinkPad/ThinkPad%20T14%20Gen%202%20Intel) | `17aa:22c9` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/55) |
| [ThinkPad T14 Gen 3](ThinkPad/ThinkPad%20T14%20Gen%203) | `17aa:22e8` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/157) |
| [ThinkPad T14 Gen 5](ThinkPad/ThinkPad%20T14%20Gen%205) | `17aa:50ee` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/172) |
| [ThinkPad T14s Gen 2 AMD](ThinkPad/ThinkPad%20T14s%20Gen%202%20AMD) | `17aa:5096` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/57) |
| [ThinkPad T14s Gen 3](ThinkPad/ThinkPad%20T14s%20Gen%203) | `17aa:22ee` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/88) |
| [ThinkPad T14s Gen 6 AMD](ThinkPad/ThinkPad%20T14s%20Gen%206%20AMD) | `17aa:50f0` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/3) |
| [ThinkPad T480](ThinkPad/ThinkPad%20T480) | `17aa:225d` | Linux or coreboot source |
| [ThinkPad T490s](ThinkPad/ThinkPad%20T490s) | `17aa:2287` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/133) |
| [ThinkPad X1 Carbon Gen 7](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%207) | `17aa:2292` | Linux or coreboot source |
| [ThinkPad X1 Carbon Gen 7 (2293)](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%207%20%282293%29) | `17aa:2293` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/181) |
| [ThinkPad X1 Carbon Gen 8](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%208) | `17aa:22be` | Linux or coreboot source |
| [ThinkPad X1 Carbon Gen 9](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%209) | `17aa:22d5` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/63) |
| [ThinkPad X1 Carbon Gen 10](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%2010) | `17aa:22e7` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/99) |
| [ThinkPad X1 Carbon Gen 11](ThinkPad/ThinkPad%20X1%20Carbon%20Gen%2011) | `17aa:2315` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/95) |
| [ThinkPad X1 Extreme Gen 3](ThinkPad/ThinkPad%20X1%20Extreme%20Gen%203) | `17aa:22c2` | Linux or coreboot source |
| [ThinkPad X1 Yoga Gen 6](ThinkPad/ThinkPad%20X1%20Yoga%20Gen%206) | `17aa:22d4` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/78) |
| [ThinkPad X1 Yoga Gen 7](ThinkPad/ThinkPad%20X1%20Yoga%20Gen%207) | `17aa:22e6` | converter author |
| [ThinkPad X13 Gen 1](ThinkPad/ThinkPad%20X13%20Gen%201) | `17aa:5082` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/187) |
| [ThinkPad X13 Gen 2 Intel](ThinkPad/ThinkPad%20X13%20Gen%202%20Intel) | `17aa:22cf` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/105) |
| [ThinkPad X13 Gen 3](ThinkPad/ThinkPad%20X13%20Gen%203) | `17aa:22ef` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/127) |
| [ThinkPad X13 Yoga Gen 1](ThinkPad/ThinkPad%20X13%20Yoga%20Gen%201) | `17aa:22ad` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/107) |
| [ThinkPad X13 Yoga Gen 2](ThinkPad/ThinkPad%20X13%20Yoga%20Gen%202) | `17aa:22d6` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/101) |
| [ThinkPad X13 Yoga Gen 4](ThinkPad/ThinkPad%20X13%20Yoga%20Gen%204) | `17aa:230d` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/97) |
| [ThinkPad X280](ThinkPad/ThinkPad%20X280) (starting point) | `17aa:2256` | coreboot source |
| [ThinkPad X390](ThinkPad/ThinkPad%20X390) | `17aa:2288` | Linux or coreboot source |
| [ThinkPad X390 Yoga](ThinkPad/ThinkPad%20X390%20Yoga) | `17aa:2294` | [Ubuntu certification](https://ubuntu.com/certified/201905-27059/18.04%20LTS) and a driver listing |
| [ThinkPad Z13 Gen 1](ThinkPad/ThinkPad%20Z13%20Gen%201) | `17aa:22f1` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/115) |

### Other Lenovo

| Laptop | Codec ID | Model matched by |
|---|---|---|
| [Lenovo IdeaPad 3 15ALC6](Lenovo/Lenovo%20IdeaPad%203%2015ALC6) | `17aa:38bc` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/103) |
| [Lenovo IdeaPad 500S-13ISK](Lenovo/Lenovo%20IdeaPad%20500S-13ISK) | `17aa:3830` | Lenovo's driver and a driver listing |
| [Lenovo IdeaPad 500S-14ISK](Lenovo/Lenovo%20IdeaPad%20500S-14ISK) | `17aa:381f` | Lenovo's driver and a driver listing |
| [Lenovo IdeaPad Pro 5 14AHP9](Lenovo/Lenovo%20IdeaPad%20Pro%205%2014AHP9) | `17aa:38d0` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/18) |
| [Lenovo IdeaPad Pro 5 14APH8](Lenovo/Lenovo%20IdeaPad%20Pro%205%2014APH8) | `17aa:38c5` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/33) |
| [Lenovo IdeaPad Pro 5 14IMH9](Lenovo/Lenovo%20IdeaPad%20Pro%205%2014IMH9) | `17aa:38ce` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/36) |
| [Lenovo IdeaPad Slim 3 16ARP10](Lenovo/Lenovo%20IdeaPad%20Slim%203%2016ARP10) | `17aa:3f88` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/124) |
| [Lenovo IdeaPad Slim 5 14ARP10](Lenovo/Lenovo%20IdeaPad%20Slim%205%2014ARP10) | `17aa:3811` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/111) |
| [Lenovo IdeaPad Slim 5 16IRH10](Lenovo/Lenovo%20IdeaPad%20Slim%205%2016IRH10) | `17aa:3817` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/194) |
| [Lenovo Legion Y540-15IRH](Lenovo/Lenovo%20Legion%20Y540-15IRH) | `17aa:3810` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/70) |
| [Lenovo Legion Y7000 2020](Lenovo/Lenovo%20Legion%20Y7000%202020) | `17aa:3872` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/93) |
| [Lenovo ThinkBook 16p G5 IRX](Lenovo/Lenovo%20ThinkBook%2016p%20G5%20IRX) | `17aa:38f9` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/76) |
| [Lenovo XiaoXinPro-13ARE 2020](Lenovo/Lenovo%20XiaoXinPro-13ARE%202020) | `17aa:387f` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/91) |
| [Lenovo Yoga 7 2-in-1 14AGP11](Lenovo/Lenovo%20Yoga%207%202-in-1%2014AGP11) | `17aa:3957` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/190) |
| [Lenovo Yoga 7 2-in-1 14AHP9](Lenovo/Lenovo%20Yoga%207%202-in-1%2014AHP9) | `17aa:38ff` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/184) |
| [Lenovo Yoga Pro 7 14APH8](Lenovo/Lenovo%20Yoga%20Pro%207%2014APH8) | `17aa:38c6` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/30) |
| [Lenovo Yoga Pro 7 14ARP8](Lenovo/Lenovo%20Yoga%20Pro%207%2014ARP8) | `17aa:38a0` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/152) |
| [Lenovo Yoga Pro 7 14ASP9](Lenovo/Lenovo%20Yoga%20Pro%207%2014ASP9) | `17aa:3903` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/51) |
| [Lenovo Yoga Pro 7 14IMH9](Lenovo/Lenovo%20Yoga%20Pro%207%2014IMH9) | `17aa:38cf` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/83) |
| [Lenovo Yoga Pro 9i 14IRP8](Lenovo/Lenovo%20Yoga%20Pro%209i%2014IRP8) | `17aa:38be` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/17) |
| [Lenovo Yoga Slim 7 14ARE05](Lenovo/Lenovo%20Yoga%20Slim%207%2014ARE05) | `17aa:380d` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/44) |
| [Lenovo Yoga Slim 7 14IMH9](Lenovo/Lenovo%20Yoga%20Slim%207%2014IMH9) | `17aa:38d8` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/155) |
| [Lenovo Yoga Slim 7 Pro 14ACH5](Lenovo/Lenovo%20Yoga%20Slim%207%20Pro%2014ACH5) | `17aa:384f` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/84) |
| [Motorola Moto Book 60 14IRH10R](Lenovo/Motorola%20Moto%20Book%2060%2014IRH10R) | `17aa:3830` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/121) |

### ASUS

| Laptop | Codec ID | Model matched by |
|---|---|---|
| [ASUS TUF Gaming A15 FA507NV](ASUS/ASUS%20TUF%20Gaming%20A15%20FA507NV) | `1043:14b3` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/34) |
| [ASUS TUF Gaming A16 FA607PV](ASUS/ASUS%20TUF%20Gaming%20A16%20FA607PV) | `1043:1c93` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/137) |
| [ASUS Vivobook Pro 15 M6500QC](ASUS/ASUS%20Vivobook%20Pro%2015%20M6500QC) | `1043:11d3` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/163) |
| [ASUS Vivobook Pro 15 N6506MJ](ASUS/ASUS%20Vivobook%20Pro%2015%20N6506MJ) | `1043:1d43` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/158) |
| [ASUS Zenbook 14 OLED UM3402YAR](ASUS/ASUS%20Zenbook%2014%20OLED%20UM3402YAR) | `1043:1683` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/168) |
| [ASUS Zenbook 14 UM3406HA](ASUS/ASUS%20Zenbook%2014%20UM3406HA) | `1043:1c03` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/134) |
| [ASUS Zenbook 14 UX3405CA UX3405MA](ASUS/ASUS%20Zenbook%2014%20UX3405CA%20UX3405MA) | `1043:1a63` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/19) |
| [ASUS Zenbook 15 UM3504DA](ASUS/ASUS%20Zenbook%2015%20UM3504DA) | `1043:18d3` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/161) |
| [ASUS Zenbook Flip 13 UX363EA](ASUS/ASUS%20Zenbook%20Flip%2013%20UX363EA) (also sold as BX363EA and UXF3000EA) | `1043:135f` | Realtek driver and driver listings |
| [ASUS Zenbook Flip 13 UX363EA (1362)](ASUS/ASUS%20Zenbook%20Flip%2013%20UX363EA%20%281362%29) (listed as UX363EA_UX371EA) | `1043:1362` | driver listing |
| [ASUS Zenbook Pro 16X OLED UX7602BZ](ASUS/ASUS%20Zenbook%20Pro%2016X%20OLED%20UX7602BZ) | `1043:16f3` | [owner report](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects/issues/117) |

### Dell

| Laptop | Codec ID | Source |
|---|---|---|
| [Dell XPS 14 DA14260](Dell/Dell%20XPS%2014%20DA14260) | see the source | [spencerbull/xps-audio-linux](https://github.com/spencerbull/xps-audio-linux), MIT |

## Where they come from

- **ThinkPad, Lenovo and ASUS:** calculated from the speaker tuning in the laptop maker's own Windows audio driver, for that codec ID: its speaker correction, its speaker filters and the "music" profile's Balanced, Detailed or Warm curve. Suzune's curve fitting turned the result into filters. No driver files are in this repository.
- **ASUS Zenbook Flip 13 UX363EA:** the same way, but from its DTS driver: the speaker equalizer of the music profile. There is one curve, so one preset. The older UX363JA uses ICEpower instead, so this isn't made for it.
- **Lenovo IdeaPad 500S-13ISK and 500S-14ISK:** the same way, but their older Dolby (2015) has only the speaker correction, so there is one preset each. It lifts the low mids and treble a lot, and on Windows a limiter keeps that in check: start at a low volume. Other laptops can share these codec IDs (the Moto Book 60 is also `17aa:3830`), so go by the model name.
- **ThinkPad X280:** a guess, not a measurement. Lenovo's driver for it keeps the tuning in an encrypted file, so this is a gentle average of similar ThinkPads (X390, T480, T490s, X13 Gen 1, X13 Yoga Gen 1). Tune it by ear, and please send what you end up with.
- **Dell XPS 14:** the tone curve of Spencer Bull's impulse response. The original also uses a bass enhancer and a compressor, which a preset can't hold.

**What they can't do:** Dolby and DTS on Windows also compress, limit or widen the sound. These presets only set the tone, so they won't sound exactly the same. Where the left and right speaker have different corrections, the preset uses the average.

**Tested by ear:** only the ThinkPad L15 Gen 2 AMD so far. The others are checked by calculation.

The model names were matched with codec IDs thanks to the owner reports collected by [speaker-tuning-to-easyeffects](https://github.com/antoinecellerier/speaker-tuning-to-easyeffects), the Linux kernel and coreboot. If you want Dolby's compressor too, that project makes full EasyEffects presets.

## Add your laptop

Tuned your own? Open a pull request or an issue with:

- the file from Suzune's **Export** button, in `Brand/Model/Model Name.txt`
- your laptop's model and codec ID
- how you made it: by ear, measured, or converted from something (with its license)

`python3 check.py` checks that every file can be read and won't clip, and rewrites `INDEX.md`, the list Suzune searches.

## License

[MIT](LICENSE). Not made or endorsed by ASUS, Dell, Dolby, DTS or Lenovo; the names belong to their owners.
