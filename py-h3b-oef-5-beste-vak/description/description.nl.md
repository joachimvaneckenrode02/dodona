# Beste vak

<p style="text-align: center;"><img src="media/banner.svg" alt="Beste vak" width="90%"></p>

## Gegeven

Op je rapport staat bij elk vak een percentage. Het programma bewaart de vakken in één lijst en de percentages in een tweede lijst.
Wat op dezelfde plaats staat in de twee lijsten, hoort bij elkaar.

Heb je voor twee vakken hetzelfde hoogste percentage, dan telt het vak dat **eerst** werd ingevoerd.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het aantal vakken | geheel getal |
| 2 | daarna voor elk vak: eerst de naam | tekst |
| 3 | en dan het percentage | kommagetal |
{: .table}

## Gevraagd

Het programma toont de twee lijsten.

Daarna toont het programma je beste vak en hoeveel vakken er **onder 50 procent** zitten.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
4
wiskunde
62.5
Frans
48
ICT
91
LO
77.5
```

verschijnt:

```text
['wiskunde', 'Frans', 'ICT', 'LO']
[62.5, 48.0, 91.0, 77.5]
Beste vak: ICT
Aantal tekorten: 1
```

### Voorbeeld 2

Bij de invoer:

```text
1
Nederlands
50
```

verschijnt:

```text
['Nederlands']
[50.0]
Beste vak: Nederlands
Aantal tekorten: 0
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
