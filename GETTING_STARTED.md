# Personalizzare la Urchin

Per partire da questa configurazione, [crea un fork](https://github.com/l0vecr4ft/urchin-zmk-firmware/fork) e abilita GitHub Actions nel tuo repository. Se hai già una copia locale, lavora direttamente nella sua cartella principale.

## Dove intervenire

| File | Contenuto |
|---|---|
| [config/urchin.keymap](config/urchin.keymap) | Tasti, layer, combo e tempi di pressione. Consulta i [codici ZMK](https://zmk.dev/docs/codes). |
| [config/urchin.json](config/urchin.json) | Posizioni e rotazioni dei tasti usate negli schemi. |
| [config/urchin.conf](config/urchin.conf) | Impostazioni comuni, alimentazione e widget. |
| [build.yaml](build.yaml) | Controller, shield e parametri specifici della metà sinistra. |
| [config/west.yml](config/west.yml) | Versione di ZMK e moduli esterni. |

## Aggiornare le mappe del README

Dopo aver modificato i tasti o la geometria, usa Python 3 dalla radice del repository. Lo script usa solo la libreria standard.

```sh
python3 scripts/keymap.py
git diff -- docs/keymap
```

Le sei mappe e la tavola A4 in [docs/keymap](docs/keymap) sono generate. Per aggiungere un nuovo codice o comportamento, aggiorna le etichette in [scripts/keymap.py](scripts/keymap.py). Se cambi i tasti di accesso o le combo, aggiorna anche le posizioni in `LAYERS`, le scorciatoie in `reference_sheet` e la guida nel [README](README.md).

## Compilare e installare

Salva la configurazione e gli SVG nello stesso commit. Dopo il push, apri **Actions** nel tuo repository e scarica il pacchetto della compilazione appena conclusa. Segui le [istruzioni di installazione](README.md#firmware).

Le modifiche salvate in [ZMK Studio](https://zmk.dev/docs/features/studio) possono avere la precedenza sulla mappa compilata. Per usare la mappa del repository, annota prima le tue personalizzazioni e usa **Restore Stock Settings** in Studio solo se vuoi scartarle.
