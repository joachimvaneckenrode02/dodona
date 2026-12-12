# Batterij

<p style="text-align: center;"><img src="media/banner.svg" alt="Batterij" width="90%"></p>

## Gegeven

Een smartphone toont bij elk batterijpercentage een korte boodschap.

| Batterij | Boodschap |
|:--|:--|
| lager dan 10 % | Laad dringend op! |
| van 10 % tot 40 % | Batterij bijna leeg. |
| van 40 % tot 90 % | Batterij in orde. |
| 90 % of hoger | Batterij vol. |
{: .table}

Een grenswaarde hoort telkens bij de **hogere** zone. Bij precies 40 % is de batterij dus in orde.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | het batterijpercentage | kommagetal |
{: .table}

## Gevraagd

Het programma toont de boodschap die bij het percentage hoort.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
63.5
```

verschijnt:

```text
Batterij in orde.
```

### Voorbeeld 2

Bij de invoer:

```text
7
```

verschijnt:

```text
Laad dringend op!
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
