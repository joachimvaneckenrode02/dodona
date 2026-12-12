# Lift

<p style="text-align: center;"><img src="media/banner.svg" alt="Lift" width="90%"></p>

## Gegeven

Voor een lift staat een rij mensen. Ze stappen één voor één in. De lift meet telkens het gewicht van wie wil instappen.

- Zou de lift door die persoon **zwaarder** worden dan het maximale gewicht, dan mag die persoon niet meer mee en sluiten de deuren.
- Staat er niemand meer in de rij, dan is de invoer **0** en sluiten de deuren ook.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het maximale gewicht van de lift in kg | geheel getal |
| 2 | daarna telkens het gewicht van de volgende persoon in kg, tot de deuren sluiten | geheel getal |
{: .table}

## Gevraagd

Het programma toont hoeveel personen er in de lift staan en hoeveel ze samen wegen.

Daarna toont het programma waarom de deuren sloten: omdat de lift vol is, of omdat iedereen mee kon.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
300
80
65
72
90
55
0
```

verschijnt:

```text
Personen in de lift: 3
Totaal gewicht: 217 kg
De lift is vol.
```

### Voorbeeld 2

Bij de invoer:

```text
400
80
65
72
0
```

verschijnt:

```text
Personen in de lift: 3
Totaal gewicht: 217 kg
Iedereen kan mee.
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
