# Prijsvergelijker

<p style="text-align: center;"><img src="media/banner.svg" alt="Prijsvergelijker" width="90%"></p>

## Gegeven

Een webshop vergelijkt de prijzen van een aantal producten.
Zijn twee producten even duur, dan geldt het product dat **eerst** werd ingevoerd als het duurste.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal producten | geheel getal |
| 2 | daarna voor elk product: eerst de naam | tekst |
| 3 | en dan de prijs in euro | kommagetal |
{: .table}

## Gevraagd

Het programma toont de naam en de prijs van het duurste product en de gemiddelde prijs van alle producten.

Daarna toont het programma de namen van alle producten die **goedkoper** zijn dan het gemiddelde, in de volgorde van de invoer.

{: .callout.callout-info}
> #### Afronden
> Rond de gemiddelde prijs af op 2 cijfers na de komma. Vergelijk de producten met het niet-afgeronde gemiddelde.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
4
muis
24.9
toetsenbord
59
scherm
189.5
webcam
45
```

verschijnt:

```text
Duurste product: scherm
Prijs: 189.5 euro
Gemiddelde prijs: 79.6 euro
Goedkoper dan het gemiddelde:
muis
toetsenbord
webcam
```

### Voorbeeld 2

Bij de invoer:

```text
1
laptop
799
```

verschijnt:

```text
Duurste product: laptop
Prijs: 799.0 euro
Gemiddelde prijs: 799.0 euro
Goedkoper dan het gemiddelde:
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
