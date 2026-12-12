# Batterij leeg

<p style="text-align: center;"><img src="media/banner.svg" alt="Batterij leeg" width="90%"></p>

## Gegeven

Een volle batterij (100 %) loopt langzaam leeg. Elk uur verliest de batterij een vast percentage
van de lading **die er op dat moment nog is**.

De gebruiker wil weten wanneer de lading **onder** een bepaalde grens zakt.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het percentage dat de batterij elk uur verliest | kommagetal |
| 2 | de grens in procent | kommagetal |
{: .table}

## Gevraagd

Het programma toont na elk uur de lading die er nog is.

Het programma stopt zodra de lading onder de grens zakt en toont na hoeveel uur dat gebeurt.

{: .callout.callout-info}
> #### Afronden
> Toon de lading afgerond op 2 cijfers na de komma. Reken altijd verder met de niet-afgeronde lading.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
20
45
```

verschijnt:

```text
Na 1 uur: 80.0 %
Na 2 uur: 64.0 %
Na 3 uur: 51.2 %
Na 4 uur: 40.96 %
Onder de grens na 4 uur.
```

### Voorbeeld 2

Bij de invoer:

```text
10
70
```

verschijnt:

```text
Na 1 uur: 90.0 %
Na 2 uur: 81.0 %
Na 3 uur: 72.9 %
Na 4 uur: 65.61 %
Onder de grens na 4 uur.
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
