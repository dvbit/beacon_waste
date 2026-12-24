# Contenitore stagno per beacon Holyiot 22049 / Sealed case for Holyiot 22049 beacons — v1.0

![Sezione](sezione.png)

Prototipo: geometria verificata a CAD, non ancora stampato né provato in acqua.
*Prototype: geometry checked in CAD, not yet printed or water-tested.*

## English

### Specification
- **R1** Holyiot 22049 beacon, Ø32 × 10 mm (manufacturer's manual), held with no vertical play.
- **R2** Flat 64 × 64 mm base for double-sided tape, blended edges to deflect knocks.
- **R3** One-piece TPU membrane: perimeter gasket plus pressable button.
- **R4** Hard-stop cover: gasket compression (0.3 mm) does not depend on screw torque.
- **R5** 4 M3 screws outside the seal, in blind holes. Battery changes leave the base in place.
- **R6** Bin name engraved on the cover.
- **R7** Target: rain and splashes, not immersion.
- **R8** No carbon-filled filaments: they attenuate Bluetooth.

### Printing
Base and cover in ASA (5 walls), membrane in TPU 95A (100% infill, 0.2 mm layers). STL files are already oriented, no supports. Per case: 4 M3×8 stainless cap screws and 4 M3 heat-set inserts (Ø4.0 mm hole, 6 mm max length).

### Assembly
1. Set the inserts flush or slightly below the mating face.
2. Insert the beacon button-up, then the membrane with its beads facing down.
3. Tighten crosswise to the hard stop.
4. Test under a tap with tissue paper in place of the beacon.
5. Degrease the lid and tape the case down. PP or PE lids need a suitable primer.

### Tuning examples (Fusion, Modify > Change Parameters)
- Button always pressed: lower `nocciolo_h` (2.0 → 1.7 mm). Button does not click: raise it (2.0 → 2.3 mm).
- Leaks: raise `schiaccio` (0.3 → 0.4 mm). Beacon too tight: raise `gioco`.

## Italiano

### Specifica
- **R1** Beacon Holyiot 22049, Ø32 × 10 mm (manuale del produttore), bloccato nella sede senza gioco verticale.
- **R2** Base piana 64 × 64 mm per biadesivo, bordi raccordati contro gli urti.
- **R3** Membrana TPU in un pezzo solo: guarnizione perimetrale e pulsante premibile.
- **R4** Coperchio con battuta rigida: la compressione della guarnizione (0,3 mm) non dipende da quanto stringi.
- **R5** 4 viti M3 all'esterno della tenuta, in fori ciechi. La batteria si cambia senza staccare la base.
- **R6** Nome del secchio inciso sul coperchio.
- **R7** Obiettivo: pioggia e schizzi, non immersione.
- **R8** Niente filamenti caricati carbonio: attenuano il segnale Bluetooth.

### Stampa (ogni contenitore)
| Pezzo | Materiale | Note |
|---|---|---|
| Base_ASA | ASA | 5 pareti, 40% riempimento |
| Coperchio_* | ASA | già capovolto, faccia incisa sul piatto, 5 pareti |
| Membrana_TPU | TPU 95A | già orientata, 100% riempimento, strati 0,2 mm, lenta |

Nessun supporto. Gli STL sono già orientati. Servono 4 viti M3×8 inox a testa cilindrica e 4 inserti a caldo M3 (foro Ø4,0 mm, lunghezza massima 6 mm).

### Montaggio
1. Pianta gli inserti a filo o appena sotto la battuta: se sporgono, la guarnizione non chiude.
2. Inserisci il beacon con il pulsante in alto, poi la membrana con i cordoni verso il basso.
3. Avvita in croce fino a battuta.
4. Prova: chiudi con carta assorbente al posto del beacon, bagna sotto il rubinetto e controlla.
5. Sgrassa il coperchio del secchio e incolla. Se è PP o PE serve un primer adatto.

### Esempi di regolazione (Fusion, Modifica > Cambia parametri)
- Il pulsante resta premuto: riduci `nocciolo_h` (2,0 → 1,7 mm).
- Il pulsante non scatta: aumenta `nocciolo_h` (2,0 → 2,3 mm).
- Passa acqua: aumenta `schiaccio` (0,3 → 0,4 mm).
- Beacon troppo stretto: aumenta `gioco`.

## File
`contenitore_beacon.f3d` parametrico · `contenitore_beacon.step` · `stl/` · `contenitore_beacon_v1.0.py` script Fusion commentato

Fonte misure / dimension source: manuale Holyiot 22049, https://robu.in/product/holyiot-22049-ble-temperature-humidity-sensor/
