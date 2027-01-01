<div align="center">

<a href="https://librecorsa.org"><img src="media/banner.jpg" alt="Nürburgring Nordschleife by LibreCorsa" width="100%" /></a>

<p>
  <a href="https://librecorsa.org/circuits"><b>▶&nbsp; Drive it in your browser</b></a>
  &nbsp;·&nbsp;
  <a href="../../releases/latest">Download</a>
  &nbsp;·&nbsp;
  <a href="docs/FORMAT.md">What's in the files</a>
  &nbsp;·&nbsp;
  <a href="docs/HOW-IT-WAS-BUILT.md">How it was built</a>
  &nbsp;·&nbsp;
  <a href="data/centreline.geojson">Map</a>
  &nbsp;·&nbsp;
  <a href="#what-you-may-do">Credit rule</a>
  &nbsp;·&nbsp;
  <a href="https://discord.gg/hCZCvsksgH">Discord</a>
</p>

<p>
  <img alt="20.8 km" src="https://img.shields.io/badge/lap-20.8%20km-CCFF00?labelColor=08090D" />
  <img alt="68 corners" src="https://img.shields.io/badge/corners-68-F5F7FA?labelColor=08090D" />
  <img alt="glTF 2.0" src="https://img.shields.io/badge/format-glTF%202.0-00E5FF?labelColor=08090D" />
  <a href="LICENSE"><img alt="CC BY-NC-SA 4.0" src="https://img.shields.io/badge/licence-CC%20BY--NC--SA%204.0-FF2A3C?labelColor=08090D" /></a>
  <a href="https://buymeacoffee.com/alpyalayg"><img alt="Buy me a coffee" src="https://img.shields.io/badge/buy%20me%20a%20coffee-alpyalayg-FFDD00?labelColor=08090D&logo=buymeacoffee&logoColor=white" /></a>
</p>

</div>

This is the Nordschleife as it looks in 2026, and you can have it. I built it for [LibreCorsa](https://librecorsa.org), my racing sim that runs in the browser, from the survey data the state of Rhineland-Palatinate gives away. No part of it comes from another game or mod.

<table>
<tr>
<td width="50%"><img src="media/karussell.jpg" alt="A race car on the concrete of the Karussell" /></td>
<td width="50%"><img src="media/graffiti.jpg" alt="Paint on the asphalt and red and white kerbs" /></td>
</tr>
<tr>
<td><img src="media/esses.jpg" alt="A corner between guard rails and fences" /></td>
<td><img src="media/rain.jpg" alt="The circuit in heavy rain" /></td>
</tr>
</table>

<p align="center"><sub>In LibreCorsa, with the <a href="https://github.com/librecorsa/lc-gt3">LC-GT3</a></sub></p>

## From laser points to a circuit

<img src="media/laser-to-circuit.jpg" alt="Adenauer Forst three times: as laser points, as a mesh and finished" width="100%" />

A plane measured the Eifel with a laser in March 2025. The bumps in the road, the kerbs, the guard rails and 116,000 trees and bushes stand where that survey put them. [Here's how](docs/HOW-IT-WAS-BUILT.md).

<img src="media/altitude.png" alt="Altitude along the lap, from 628 m near the start to 335 m past Breidscheid and back up" width="100%" />

## Get it

The models are on the [release page](../../releases/latest), because they're too big for git:

| File | For |
| :-- | :-- |
| `nordschleife.glb` | The circuit, for Blender, Unity, Unreal, Godot or your own engine |
| `nordschleife-trees.glb` and `nordschleife-forest.csv.gz` | The trees, and the list of where they stand |
| `nordschleife-physics.glb` | Road, kerbs, ground and walls as simple surfaces to drive on and bump into |
| `nordschleife-web.glb` and `nordschleife-web-forest.glb` | The small versions the game loads, for three.js |

The [centreline](data/centreline.csv), the [corners](data/corners.csv) and the [racing line](data/track_data.json) are in this repository. [FORMAT.md](docs/FORMAT.md) explains the parts, the axes and how to get from the model to real coordinates.

### In Blender

Put the first three files in one folder and run:

```bash
blender --python tools/blender_import.py -- /path/to/the/folder
```

It loads the circuit and plants the whole forest.

<img src="media/blender.jpg" alt="Adenauer Forst with its forest, rendered in Blender" width="100%" />

## What you may do

You may use it, change it and share it, for example in your own game, as a mod for another sim, in a video or in a render. The licence is [CC BY-NC-SA 4.0](LICENSE), and it asks for three things:

1. **Credit LibreCorsa.** Your website, mod page, video description or credits screen has to say where the circuit comes from.
2. **Don't sell it.** No paid downloads, no paywalls.
3. **Pass it on the same way.** If you change it and share it, it stays under this licence.

<a href="https://librecorsa.org"><img src="media/circuit-by-librecorsa.svg" alt="Circuit by LibreCorsa" height="48" /></a>

Use this badge ([for light pages](media/circuit-by-librecorsa-on-light.svg), [in one colour](media/circuit-by-librecorsa-mono.svg)) or this text, and keep the survey's credit with it:

```html
Nürburgring Nordschleife by <a href="https://librecorsa.org">LibreCorsa</a>, CC BY-NC-SA 4.0.
Contains © GeoBasis-DE / LVermGeoRP 2025, dl-de/by-2-0, www.lvermgeo.rlp.de [data edited].
Names © OpenStreetMap contributors.
```

[ATTRIBUTION.md](ATTRIBUTION.md) lists everything it was made from. Want to use it in something you sell? [Ask me](https://github.com/librecorsa/librecorsa/discussions).

## Support my work

This is free, and so is the game it comes from. If it saved you some work, you can [buy me a coffee](https://buymeacoffee.com/alpyalayg). You don't have to.

## Help

If you know the place and something is off, open an issue with the spot on the lap and a photo you took yourself. If you made something with it, I'd love to see it: [Discord](https://discord.gg/hCZCvsksgH), [r/librecorsa](https://www.reddit.com/r/librecorsa/).

From [LibreCorsa](https://librecorsa.org), created by [Velosoft Studios](https://velosoft.dev).

Nürburgring and Nordschleife are names of the circuit's owner, who has no part in this project.
