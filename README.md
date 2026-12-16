# Urchin · ZMK per macOS

Tastiera split da **34 tasti** con sei layer, due controller nice!nano v2 e due display nice!view. La metà destra comunica via Bluetooth con la sinistra. La sinistra invia i tasti al Mac via Bluetooth o USB.

**[Tutti i layer su una pagina A4](docs/keymap/urchin.svg)** · [Combo](#combo) · [Bluetooth](#4-bt) · [Configurazione](#configurazione) · [Firmware](#firmware)

## 0. BASE

![BASE. QWERTY con modificatori sulla riga centrale. Da sinistra i pollici controllano Tab, Spazio, Backspace e Invio.](docs/keymap/base.svg)

**Come leggere le mappe** — In BASE la scritta grande indica il tocco, quella piccola la pressione prolungata. Negli altri layer il colore evidenzia i tasti di accesso. Il punto su fondo scuro indica un tasto senza azione (`&none`). I simboli seguono i codici US della [keymap](config/urchin.keymap) e possono cambiare con il layout impostato in macOS.

| Pollice, da sinistra a destra | Tocco | Pressione prolungata |
|---|---|---|
| Sinistro esterno | Tab | [NSYM · Numeri e simboli](#1-nsym) |
| Sinistro interno | Spazio | [NAV · Navigazione e media](#2-nav) |
| Destro interno | Backspace | [FUN · Funzioni e virgolette](#3-fun) |
| Destro esterno | Invio | Invio |

**Modificatori sulla riga centrale** — Tieni premuto <kbd>A</kbd> o <kbd>;</kbd> per Ctrl, <kbd>S</kbd> o <kbd>L</kbd> per Cmd, <kbd>D</kbd> o <kbd>K</kbd> per Option, <kbd>F</kbd> o <kbd>J</kbd> per Shift. Tieni <kbd>G</kbd> o <kbd>H</kbd> per **⌃⌥⌘** (Ctrl + Option + Cmd).

**Cancellazione** — <kbd>Shift</kbd> + <kbd>Backspace</kbd> cancella in avanti anche in NSYM e NAV. Per cancellare più caratteri di seguito, tocca Backspace, rilascialo e ripremilo entro 200 ms tenendolo premuto. Funziona anche con Spazio e con le lettere della riga centrale.

## Combo

Premi i due tasti entro **50 ms**. Le posizioni sono quelle di BASE e le quattro combo sono definite su tutti i layer.

| Tasti | Azione |
|---|---|
| <kbd>Q</kbd> + <kbd>W</kbd> | Esc |
| <kbd>F</kbd> + <kbd>J</kbd> | Caps Word per scrivere una parola in maiuscolo |
| <kbd>Q</kbd> + <kbd>P</kbd> | Tieni premuti per accedere a [BT](#4-bt) |
| <kbd>Tab</kbd> + <kbd>Spazio</kbd> | Attiva o disattiva [MOUSE](#5-mouse) |

Caps Word resta attivo anche con `#`, Backspace, Canc, `-` e `_`. Lo spazio lo termina.

## 1. NSYM

Tieni <kbd>Tab</kbd>. A sinistra trovi le parentesi, a destra il tastierino numerico con lo zero sotto il pollice. Per scrivere `<` e `>` sul layout US usa Shift con virgola e punto in BASE.

![NSYM. Quadre su E e R, graffe su X e B, tonde su C e V. Numeri da 7 a 9, da 4 a 6 e da 1 a 3 sulla destra.](docs/keymap/nsym.svg)

## 2. NAV

Tieni <kbd>Spazio</kbd>. Usa la mano sinistra per modificatori, volume e riproduzione, la destra per muovere il cursore. Per selezionare testo, aggiungi <kbd>F</kbd> (Shift) e usa le frecce.

![NAV. Frecce sinistra, giù, su e destra su H, J, K e L. Sotto ci sono Home, pagina giù, pagina su e Fine.](docs/keymap/nav.svg)

## 3. FUN

Tieni <kbd>Backspace</kbd>. I tasti funzione seguono la stessa disposizione dei numeri in NSYM. <kbd>Invio</kbd> diventa F10. Caps Lock è sulla posizione di <kbd>Z</kbd>.

![FUN. A sinistra tilde, barra inversa, accento grave, apici e virgolette. A destra F1–F10.](docs/keymap/fun.svg)

## 4. BT

Tieni <kbd>Q</kbd> + <kbd>P</kbd> e premi uno dei tasti indicati. I comandi sono duplicati sulle due metà.

![BT. Profili 0, 1 e 2 sulle colonne interne. Cambio uscita su V o M. Eliminazione del legame su R o U.](docs/keymap/bt.svg)

| Posizioni in BASE | Comando |
|---|---|
| <kbd>T</kbd> o <kbd>Y</kbd> | Seleziona il profilo 0 |
| <kbd>G</kbd> o <kbd>H</kbd> | Seleziona il profilo 1 |
| <kbd>B</kbd> o <kbd>N</kbd> | Seleziona il profilo 2 |
| <kbd>V</kbd> o <kbd>M</kbd> | Alterna l’uscita USB e Bluetooth, anche con il cavo collegato |
| <kbd>R</kbd> o <kbd>U</kbd> | **Elimina l’associazione** del profilo attivo (`BT_CLR`) |
| <kbd>A</kbd> o <kbd>;</kbd> | Entra nel bootloader della metà corrispondente |
| <kbd>Z</kbd> o <kbd>/</kbd> | Sblocca [ZMK Studio](https://zmk.studio/) |

Per abbinare un secondo Mac scegli un profilo libero e seleziona **urchin** nelle impostazioni Bluetooth del Mac. Per tornare al primo seleziona di nuovo il suo profilo.

## 5. MOUSE

Premi insieme i due pollici sinistri (<kbd>Tab</kbd> + <kbd>Spazio</kbd>) e rilasciali. Ripeti la combo per tornare alla scrittura.

![MOUSE. H, J, K e L muovono il puntatore. La riga sotto scorre nelle stesse direzioni. I pollici destri fanno clic sinistro e destro.](docs/keymap/mouse.svg)

## Configurazione

### Reattività e display

La configurazione della **metà sinistra** in [build.yaml](build.yaml) riprende la prova 7. Nelle prove su Mac la digitazione è risultata più fluida riducendo la priorità del display. Con un periodo di 50 ms gli indicatori di batteria e layer sono rimasti leggibili durante l’uso.

| Parametro della centrale | Valore | Effetto |
|---|---|---|
| `CONFIG_ZMK_DISPLAY_DEDICATED_THREAD_PRIORITY` | `10` | Il thread che invia i tasti via BLE ha priorità 5 e può interrompere il lavoro grafico. In Zephyr il numero più basso ha la precedenza. |
| `CONFIG_ZMK_DISPLAY_TICK_PERIOD_MS` | `50` | A display attivo ZMK richiama il gestore grafico ogni 50 ms anziché ogni 10 ms. |
| `CONFIG_BT_GAP_AUTO_UPDATE_CONN_PARAMS` | `n` | Disattiva la richiesta automatica di aggiornamento dei parametri BLE da parte di Zephyr. |
| `CONFIG_BT_PERIPHERAL_PREF_LATENCY` | `0` | Esprime la preferenza di partecipare a ogni evento BLE. Il Mac può negoziare un valore diverso. |
| `CONFIG_ZMK_STUDIO` | `y` | Consente di modificare la mappa con Studio. Lo snippet `studio-rpc-usb-uart` abilita il collegamento via USB. |

Durante il confronto tra display spento, priorità 10 e periodo di 50 ms, macOS ha registrato **15 ms** di intervallo e `latency(22)` in tutti e tre i casi. Il 22 indica quanti eventi la periferica può saltare quando non ha dati da inviare. Questi log descrivono la connessione. Per misurare il ritardo fra pressione e comparsa del carattere serve una misura separata.

### Impostazioni comuni

[config/urchin.conf](config/urchin.conf) abilita Bluetooth a **+8 dBm**, emulazione del mouse e sonno profondo dopo **30 minuti** di inattività. Al risveglio la riconnessione può richiedere qualche secondo.

Ogni nice!view mostra la batteria della propria metà. La schermata personalizzata include layer, indicatori HID e modificatori macOS. A destra resta l’animazione del gatto con le impostazioni grafiche originali.

### Tempi di digitazione

| Comportamento | Parametri in [urchin.keymap](config/urchin.keymap) |
|---|---|
| Modificatori sulla riga centrale (`hrm`) | `balanced`, soglia 200 ms. Entro 150 ms da un altro tasto non modificatore la lettera viene emessa subito. |
| Spazio e Backspace (`lqt` e `lqt_bd`) | `tap-preferred`, soglia 200 ms. Tab usa il comportamento standard `&lt`. |
| Ripetizione rapida (`quick-tap-ms`) | 200 ms per `hrm`, `lqt` e `lqt_bd`. |
| Combo (`timeout-ms`) | 50 ms per tutte e quattro le combinazioni. |

## Firmware

[GitHub Actions](https://github.com/l0vecr4ft/urchin-zmk-firmware/actions/workflows/build.yml?query=branch%3Amain) compila [ZMK v0.3.0](https://github.com/zmkfirmware/zmk/releases/tag/v0.3.0) per [Urchin](https://github.com/duckyb/urchin) con i moduli [urchin-zmk-module](https://github.com/duckyb/urchin-zmk-module) e [zmk-nice-oled](https://github.com/mctechnology17/zmk-nice-oled). Le revisioni sono in [west.yml](config/west.yml).

1. Apri l’ultima compilazione riuscita di `main` e scarica **firmware.zip** dalla sezione *Artifacts*.
2. Collega al Mac via USB la metà da aggiornare ed entra nel bootloader con il [tasto Boot](https://zmk.dev/docs/keymaps/behaviors/reset#split-keyboards) del layer BT o premi due volte il pulsante di reset.
3. Copia sul volume USB il file `.uf2` con il prefisso corrispondente. La scheda si riavvia. Ripeti sull’altra metà se necessario.

| Prefisso del file | Destinazione |
|---|---|
| `urchin_left` | Sinistra, centrale con ZMK Studio e display a 50 ms |
| `urchin_right` | Destra, periferica con animazione |
| `settings_reset` | Solo per il ripristino delle impostazioni persistenti |

> [!WARNING]
> `settings_reset` cancella anche le associazioni Bluetooth. Per un aggiornamento normale usa solo il firmware della metà interessata. Per ripristinare il collegamento tra le metà segui la [procedura ZMK](https://zmk.dev/docs/troubleshooting/connection-issues).

Per modificare la mappa e rigenerare gli schemi, vedi la [guida alla personalizzazione](GETTING_STARTED.md).
