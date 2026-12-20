# Optocoupler DC Estimator

A simplified phototransistor optocoupler model estimates LED current, collector current and output voltage.

## Run

```sh
python simulator.py
python -m unittest -v
```

## Architecture

Input → validation / processing → output

## Files

- `simulator.py`
- `test_simulator.py`

## Scope and limitations

Illustrative low-voltage DC model, not SPICE or an isolation safety design. CTR and saturation voltage must be verified from the selected component datasheet; ignores tolerances, leakage, switching and temperature.

## Status

Independent learning portfolio prototype. See test instructions above. No employer material or claimed hardware validation.

[Engineering validation report](https://github.com/sam08git/sam08git/blob/main/VALIDATION.md)
