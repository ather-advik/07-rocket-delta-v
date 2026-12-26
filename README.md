# rocket-delta-v

A direct calculator for the ideal rocket-equation velocity increment from specific impulse and initial/final mass.

## How it works

The model computes Δv = Isp g₀ ln(m₀/mf), with standard gravity g₀ = 9.80665 m/s² by default. Inputs must be positive and final mass cannot exceed initial mass.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m rocket_delta_v "{"isp_s":300,"mass_initial_kg":1000,"mass_final_kg":500}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

This is the ideal mass-ratio equation. It does not include gravity losses, drag, staging details, finite burn effects, or engine performance variation; it is a calculation aid, not a vehicle performance prediction.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
