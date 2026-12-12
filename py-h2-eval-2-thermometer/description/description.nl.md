# Thermometer

<p style="text-align: center;"><img src="media/banner.svg" alt="Thermometer" width="90%"></p>

## Gegeven

Een slimme thermometer toont bij elke temperatuur een korte boodschap.

| Temperatuur | Boodschap |
|:--|:--|
| lager dan 0 °C | Het vriest. |
| van 0 °C tot 15 °C | Het is koud. |
| van 15 °C tot 25 °C | Het is aangenaam. |
| 25 °C of hoger | Het is warm. |
{: .table}

Een grenswaarde hoort telkens bij de **warmere** zone. Bij precies 15 °C is het dus aangenaam.

## Invoer

| Volgorde | Gegeven | Type |
|:--:|:--|:--|
| 1 | de temperatuur in °C | kommagetal |
{: .table}

## Gevraagd

Het programma toont de boodschap die bij de temperatuur hoort.

## Voorbeelden

### Voorbeeld 1

Bij de invoer:

```text
18.5
```

verschijnt:

```text
Het is aangenaam.
```

### Voorbeeld 2

Bij de invoer:

```text
-3
```

verschijnt:

```text
Het vriest.
```

Test je programma eventueel eerst in [Papyros](https://papyros.dodona.be/).
