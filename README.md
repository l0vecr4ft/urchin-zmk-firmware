# Urchin: firmware ZMK

Firmware ZMK per la tastiera [Urchin](https://github.com/duckyb/urchin) (34 tasti, split wireless).

> [!IMPORTANT]
> I simboli indicati sotto sono i keycode ZMK (nomi US, ad esempio `,` + Shift = `<`), non i caratteri che compaiono a schermo: questi dipendono dal layout di tastiera impostato nel sistema operativo.

## Hardware e build

| Componente | Dettaglio |
|:---|:---|
| Controller | nice!nano v2 |
| Display | nice!view (con `nice_view_adapter` e shield `nice_epaper`) gestito dal modulo [zmk-nice-oled](https://github.com/mctechnology17/zmk-nice-oled) |
| ZMK | `v0.3.0` |
| Moduli | [`urchin-zmk-module`](https://github.com/duckyb/urchin-zmk-module), [`zmk-nice-oled`](https://github.com/mctechnology17/zmk-nice-oled) (entrambi su `main`) |
| Extra | ZMK Studio abilitato sulla metà sinistra (snippet `studio-rpc-usb-uart`) |

Il firmware viene compilato da GitHub Actions a ogni push: scarica gli artifact dall'ultima run riuscita e segui la [guida ZMK per il flash](https://zmk.dev/docs/user-setup#installing-the-firmware). La build produce:

* `urchin_left` (central, con Studio)
* `urchin_right`
* `settings_reset` (per azzerare i profili Bluetooth)

Per creare una configurazione tua a partire da questa, vedi [GETTING_STARTED.md](./GETTING_STARTED.md).

## Impostazioni (`config/urchin.conf` e `config/nice_epaper.conf`)

* Bluetooth con potenza TX aumentata (+8 dBm)
* Puntatore/mouse emulato (`CONFIG_ZMK_POINTING`)
* Deep sleep dopo 30 minuti di inattività
* Display attivo con schermata di stato personalizzata (`nice_epaper`): layer attivo, indicatori HID e modificatori (simboli macOS), batteria per ogni metà, animazione del gatto sulla metà destra, niente WPM

## Layer

La tastiera ha 6 layer. Legenda: `·` = nessuna azione (`&none`).

### 0. BASE

I modificatori sulla home row sono *home row mods*: tenuti premuti diventano modificatori, toccati scrivono la lettera.

```
 Q       W       E       R       T          Y       U       I       O       P
 A/Ctrl  S/Cmd   D/Alt   F/Shift G/Hyper    H/Hyper J/Shift K/Alt   L/Cmd   ;/Ctrl
 Z       X       C       V       B          N       M       ,       .       /

                         Tab/NSYM Spc/NAV   Bksp/FUN Enter
```

* **Hyper** = Ctrl+Alt+Gui insieme.
* Tab (pollice sinistro) tenuto = layer NSYM, Spazio tenuto = layer NAV, Backspace (pollice destro) tenuto = layer FUN. `,` e `.` sono tasti normali: con Shift danno `<` e `>`.
* Gli HRM usano un unico behavior, `hrm`: `balanced`, tapping term 200 ms, quick-tap 200 ms, idle richiesto 150 ms. Non c'è filtro per mano, quindi le scorciatoie con modificatore e tasto sulla stessa mano funzionano. Il quick-tap permette di ripetere una lettera con un doppio tap veloce (tap, rilascio, nuova pressione entro 200 ms, anche tenuta premuta). Space e backspace sui pollici usano `lqt`, un layer-tap con lo stesso quick-tap, così si possono tenere premuti dopo un tap.
* **Backspace + Shift = Canc**: il behavior `bspc_del` (mod-morph) invia `Delete` se Shift è attivo, altrimenti `Backspace`. È usato sul pollice destro (`lqt_bd`, layer-tap con quick-tap) e nei layer NSYM e NAV.

### 1. NSYM: numeri e simboli (tieni Tab)

```
 \       ~       `       '       "          7       8       9       -       /
 Ctrl    Cmd     Alt     Shift   ·          4       5       6       Shift+= Shift+8
 ·       ·       ·       ·       ·          1       2       3       ,       =

                         ·       ·          Bksp    0
```

### 2. NAV: navigazione e media (tieni Spazio)

```
 ·       Mute    Vol-    Vol+    ·          ·       ·       ·       ·       ·
 Ctrl    Cmd     Alt     Shift   ·          ←       ↓       ↑       →       ·
 ·       Prev    Next    Play    ·          Home    PgDn    PgUp    End     ·

                         ·       ·          Bksp    ·
```

### 3. FUN: tasti funzione (tieni Backspace)

```
 ·       ·       ·       ·       CapsLock   F7      F8      F9      ·       ·
 Ctrl    Cmd     Alt     Shift   ·          F4      F5      F6      ·       ·
 ·       ·       ·       ·       ·          F1      F2      F3      ·       ·

                         ·       ·          ·       F10
```

### 4. BT: Bluetooth e sistema (combo Q+P)

```
 ·       ·       ·       BT clr  BT 0       BT 0    BT clr  ·       ·       ·
 Boot    ·       ·       ·       BT 1       BT 1    ·       ·       ·       Boot
 Studio  ·       ·       Out tog BT 2       BT 2    Out tog ·       ·       Studio
```

* `BT 0/1/2` = selezione del profilo Bluetooth (replicata su entrambe le mani), `BT clr` = cancella il profilo corrente.
* `Out tog` = alterna uscita USB/Bluetooth, `Boot` = bootloader, `Studio` = sblocca ZMK Studio.

### 5. MOUSE: controllo mouse (toggle: combo dei due pollici sinistri)

```
 ·       ·       ·       ·       ·          ·       ·       ·       ·       ·
 Ctrl    Cmd     Alt     Shift   ·          Mouse←  Mouse↓  Mouse↑  Mouse→  ·
 ·       ·       ·       ·       ·          Scroll← Scroll↓ Scroll↑ Scroll→ ·

                         ·       ·          Click L Click R
```

## Combo

Tutte con finestra di 50 ms e senza filtro sul tempo di inattività. Le combo delle parentesi sono attive **solo sul layer BASE**; le altre su tutti i layer. Le posizioni indicate sono quelle del layer BASE.

| Combo | Tasti | Azione | Layer |
|:---|:---|:---|:---|
| Escape | Q + W | `Esc` | tutti |
| Caps Word | F + J | Caps Word | tutti |
| Bluetooth | Q + P | Layer BT (finché tenuti) | tutti |
| Mouse | Tab + Spazio (pollici sinistri) | Attiva/disattiva il layer MOUSE | tutti |
| `{` | W + S | `Shift+[` | BASE |
| `[` | E + D | `[` | BASE |
| `(` | R + F | `Shift+9` | BASE |
| `<` | F + V | `Shift+,` | BASE |
| `>` | J + M | `Shift+.` | BASE |
| `)` | U + J | `Shift+0` | BASE |
| `]` | I + K | `]` | BASE |
| `}` | O + L | `Shift+]` | BASE |

Caps Word resta attivo anche con `POUND`, `Backspace`, `Canc`, `-` e `_`.
