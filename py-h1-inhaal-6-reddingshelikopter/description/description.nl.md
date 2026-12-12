# Reddingshelikopter

<p style="text-align: center;"><img src="media/banner.svg" alt="Reddingshelikopter" width="90%"></p>

## Gegeven

Een reddingshelikopter vliegt in een rechte lijn van de basis naar een ongeval.
Beide plaatsen krijgen coördinaten (x, y) op een kaart. Eén eenheid op de kaart is **1 kilometer**.

- De vliegtijd wordt geteld in **begonnen minuten**.
- De tank bevat bij het vertrek **600 liter** brandstof.
- Elke minuut vliegen kost **4.5 liter** brandstof.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de x-coördinaat van de basis | geheel getal |
| 2 | de y-coördinaat van de basis | geheel getal |
| 3 | de x-coördinaat van het ongeval | geheel getal |
| 4 | de y-coördinaat van het ongeval | geheel getal |
| 5 | de snelheid van de helikopter in kilometer per uur | kommagetal |
{: .table}

## Gevraagd

Het programma toont de afstand tussen de basis en het ongeval.

Daarna toont het programma de vliegtijd in uren en minuten en hoeveel liter brandstof er bij het ongeval nog over is.

{: .callout.callout-info}
> #### Afronden
> Rond de afstand af op 2 cijfers na de komma en de brandstof op 1 cijfer na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
0
0
40
60
210
```

verschijnt:

```text
Afstand: 72.11 km
Vliegtijd: 0 u 21 min
Brandstof over: 505.5 liter
```

### Voorbeeld 2

Bij de invoer:

```text
12
8
15
12
180
```

verschijnt:

```text
Afstand: 5.0 km
Vliegtijd: 0 u 2 min
Brandstof over: 591.0 liter
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
