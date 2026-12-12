# Klassement

<p style="text-align: center;"><img src="media/banner.svg" alt="Klassement" width="90%"></p>

## Gegeven

Na een quiz vergelijkt de jury de scores van alle deelnemers.
Hebben twee deelnemers dezelfde hoogste score, dan wint de deelnemer die **eerst** werd ingevoerd.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal deelnemers | geheel getal |
| 2 | daarna voor elke deelnemer: eerst de naam | tekst |
| 3 | en dan de score | kommagetal |
{: .table}

## Gevraagd

Het programma toont de naam en de score van de winnaar en de gemiddelde score van alle deelnemers.

Daarna toont het programma de namen van alle deelnemers die **lager** scoren dan het gemiddelde, in de volgorde van de invoer.

{: .callout.callout-info}
> #### Afronden
> Rond de gemiddelde score af op 2 cijfers na de komma. Vergelijk de deelnemers met het niet-afgeronde gemiddelde.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
4
Lotte
31.5
Mats
44
Noor
72.5
Sem
40
```

verschijnt:

```text
Winnaar: Noor
Score: 72.5 punten
Gemiddelde score: 47.0 punten
Lager dan het gemiddelde:
Lotte
Mats
Sem
```

### Voorbeeld 2

Bij de invoer:

```text
1
Jade
55
```

verschijnt:

```text
Winnaar: Jade
Score: 55.0 punten
Gemiddelde score: 55.0 punten
Lager dan het gemiddelde:
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
