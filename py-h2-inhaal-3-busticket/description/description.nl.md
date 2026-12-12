# Busticket

<p style="text-align: center;"><img src="media/banner.svg" alt="Busticket" width="90%"></p>

## Gegeven

Een busticket kost **3.5 euro**. Er gelden deze regels:

- Kinderen **jonger dan 12** en mensen van **65 jaar of ouder** rijden gratis.
- Reizigers met een klantenkaart die **jonger dan 26** zijn, krijgen **50 % korting**.
- Andere reizigers met een klantenkaart krijgen **20 % korting**.
- Alle anderen betalen de volle prijs.

Wie gratis mag meerijden, heeft geen korting meer nodig.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de leeftijd in jaren | geheel getal |
| 2 | heeft een klantenkaart: `ja` of `nee` | tekst |
{: .table}

## Gevraagd

Het programma toont wat het ticket kost.

{: .callout.callout-info}
> #### Afronden
> Rond de prijs af op 2 cijfers na de komma.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
19
ja
```

verschijnt:

```text
Ticket: 1.75 euro
```

### Voorbeeld 2

Bij de invoer:

```text
41
nee
```

verschijnt:

```text
Ticket: 3.5 euro
```

### Voorbeeld 3

Bij de invoer:

```text
8
ja
```

verschijnt:

```text
Ticket: gratis
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
