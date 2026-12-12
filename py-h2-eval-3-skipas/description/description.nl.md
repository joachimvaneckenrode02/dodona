# Skipas

<p style="text-align: center;"><img src="media/banner.svg" alt="Skipas" width="90%"></p>

## Gegeven

Een dagpas voor het skigebied kost **47.5 euro**. Er gelden deze regels:

- Kinderen **jonger dan 6** en mensen van **75 jaar of ouder** skiën gratis.
- Leden van de skiclub die **jonger dan 18** zijn, krijgen **50 % korting**.
- Andere leden van de skiclub krijgen **10 % korting**.
- Alle anderen betalen de volle prijs.

Wie gratis mag skiën, heeft geen korting meer nodig.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de leeftijd in jaren | geheel getal |
| 2 | lid van de skiclub: `ja` of `nee` | tekst |
{: .table}

## Gevraagd

Het programma toont wat de dagpas kost.

{: .callout.callout-info}
> #### Afronden
> Rond de prijs af op 2 cijfers na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
15
ja
```

verschijnt:

```text
Dagpas: 23.75 euro
```

### Voorbeeld 2

Bij de invoer:

```text
34
nee
```

verschijnt:

```text
Dagpas: 47.5 euro
```

### Voorbeeld 3

Bij de invoer:

```text
4
ja
```

verschijnt:

```text
Dagpas: gratis
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
