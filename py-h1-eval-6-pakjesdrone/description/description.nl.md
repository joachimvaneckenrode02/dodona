# Pakjesdrone

<p style="text-align: center;"><img src="media/banner.svg" alt="Pakjesdrone" width="90%"></p>

## Gegeven

Een drone brengt een pakje in een rechte lijn van het depot naar een klant.
Beide plaatsen krijgen coördinaten (x, y) op een kaart. Eén eenheid op de kaart is **1 meter**.

- De vliegtijd wordt geteld in **begonnen seconden**.
- De batterij is bij het vertrek volledig opgeladen (100 %).
- Elke seconde vliegen kost **0.4 %** batterij.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de x-coördinaat van het depot | geheel getal |
| 2 | de y-coördinaat van het depot | geheel getal |
| 3 | de x-coördinaat van de klant | geheel getal |
| 4 | de y-coördinaat van de klant | geheel getal |
| 5 | de snelheid van de drone in meter per seconde | kommagetal |
{: .table}

## Gevraagd

Het programma toont de afstand tussen het depot en de klant.

Daarna toont het programma de vliegtijd in minuten en seconden en hoeveel procent batterij er bij de klant nog over is.

{: .callout.callout-info}
> #### Afronden
> Rond de afstand af op 2 cijfers na de komma en de batterij op 1 cijfer na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
0
0
400
600
9.5
```

verschijnt:

```text
Afstand: 721.11 m
Vliegtijd: 1 min 16 s
Batterij over: 69.6 %
```

### Voorbeeld 2

Bij de invoer:

```text
120
80
150
120
12
```

verschijnt:

```text
Afstand: 50.0 m
Vliegtijd: 0 min 5 s
Batterij over: 98.0 %
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
