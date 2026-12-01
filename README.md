# foamy

An agent-based model of sprayed, bio-based cellulose foam drying on bamboo joints. It runs in Rhino 8 / Grasshopper on top of [ABxM.Core](https://github.tik.uni-stuttgart.de/icd/ABxM.Core).

When wet foam dries between two bamboo culms, it shrinks, hardens from the outside in, and pulls into a taut, curved web. The project explores this shrinkage as a form-finding process.

> **Status:** early prototype. The parameters are assumptions and have not been calibrated against physical specimens yet.

## How it works

Each `FoamAgent` represents a small region of foam (water, solids and air). At every step, its behaviors run in this order:

| # | Behavior | What it does |
|---|---|---|
| 1 | `AttachmentBehavior` | Fixes agents that start close to the bamboo surface |
| 2 | `DiffusionBehavior` | Moves water between nearby agents, from wet to dry |
| 3 | `EvaporationBehavior` | Removes water from agents exposed to air |
| 4 | `HardeningBehavior` | Marks an agent as hardened once it is dry enough |
| 5 | `ShrinkageBehavior` | Shortens the bonds between agents as they dry; hardened agents move more slowly |

The order matters: hardening uses the water left after evaporation, and shrinkage uses the attached and hardened states set before it.

## Requirements

- Windows with Rhino 8 and Grasshopper (Python 3 script components)
- ABxM.Core 1.7.0, installed for Grasshopper

## Quick start

1. Clone the repository and keep the `.ghx` files inside it, so that they can find `src/foamy`:

   ```bash
   git clone https://github.com/jerry84562/foamy.git
   ```

2. Open an example in Grasshopper (set the Rhino model units to millimeters).
3. Press the **reload** button to import `foamy`.
4. Press **reset** on the solver.
5. Enable the **Trigger** and set the **run** toggle to `True`.

After editing the Python code, press **reload**, recompute the behavior and agent components, and then press **reset**.

## Examples

| File | Description |
|---|---|
| [simulation_01.ghx](examples/simulation_01.ghx) | A small block of foam drying on a flat panel; runs quickly |
| [simulation_bamboo.ghx](examples/simulation_bamboo.ghx) | Foam sprayed from above onto two crossing bamboo culms; about 2000 agents, slow |

## Project structure

```text
src/foamy/
  agents.py      FoamAgent and the data it stores
  behaviors.py   the five behaviors
  physics.py     formulas: exposure, evaporation, diffusion, shrinkage
  params.py      all parameters and their units
  factory.py     starting points for a block of foam
  gh_bridge.py   Python to .NET conversion
  loader.py      loads Rhino and ABxM assemblies
examples/        Grasshopper definitions
tests/           tests (work in progress)
```

## Main parameters

All values are set in [params.py](src/foamy/params.py).

| Parameter | Value | Meaning |
|---|---|---|
| `SPACING` | 4.0 mm | Distance between agents; also sets the mass of each agent |
| `DT` | 60 s | Simulated time per step |
| `EVAP_RATE` | 5e-6 g/s | Evaporation of a fully exposed agent |
| `DIFF_RATE` | 3e-5 1/s | Speed of water exchange between agents |
| `SHRINK_MAX` | 0.3 | Bond shortening when fully dry |
| `ATTACH_DISTANCE` | 3.0 mm | Agents this close to the bamboo are attached |
| `HARDEN_WETNESS` | 0.05 | Agents harden at or below this fraction of their initial water |
| `DRY_MOBILITY` | 0.1 | Movement of hardened agents relative to wet ones |

## Known limitations

- No gravity, cracking, internal cavities or collision with the bamboo.
- Exposure to air is estimated from six directions only.
- Hardened agents move slowly instead of having a real stiffness, so the result depends on the number of steps. Compare runs at the same average wetness.
- Thousands of agents take seconds per step.

## License

[MIT](LICENSE)
