# What's in the files

## Axes and units

Everything is in metres and stands in the same place, so the files fit together without moving anything.

- `x` points east, `y` up, `z` south. That is glTF's own layout. Blender turns it to `z` up by itself.
- The lap runs clockwise and starts at the start line of T13, at `s = 0`.

To get back to the real world:

```text
easting  = 355107  + x      UTM zone 32N, EPSG:25832
northing = 5580564 - z
height   = 329.79  + y      above sea level, DHHN2016
```

## Models (on the release page)

| File | What it is |
| :-- | :-- |
| `nordschleife.glb` | The circuit as plain glTF 2.0, with JPEG and PNG textures. For Blender, Unity, Unreal, Godot and anything else that reads glTF. 2.3 million triangles, 49 materials |
| `nordschleife-physics.glb` | What the wheels and the car touch: closed surfaces for road, kerb, runoff, gravel and grass, and the walls. No textures |
| `nordschleife-trees.glb` | The trees, bushes and grass, once each. Trees have four levels of detail, `LOD0` to `LOD3` |
| `nordschleife-forest.csv.gz` | Where they stand: 116,006 trees and bushes and 78,208 tufts of grass |
| `nordschleife-web.glb` | The circuit as the game loads it: small, with meshopt compression, WebP textures and simpler versions for far away. For three.js |
| `nordschleife-web-forest.glb` | The forest for the same purpose, with `EXT_mesh_gpu_instancing` |

### Parts of `nordschleife.glb`

Names tell you what a part is. Long parts are cut into pieces along the lap, with a number at the end.

| Name | Part |
| :-- | :-- |
| `Road_Asphalt`, `Road_Concrete`, `Road_Brick`, `Road_Line` | The road and its white lines |
| `Kerb`, `Kerb_Strip`, `Kerb_Rows` | Kerbs and the paving behind them |
| `Runoff_…`, `Gravel_Trap_…` | Paved runoff and gravel |
| `Grass_…`, `ground_near`, `ground_wood`, `terrain…` | Ground, from the verge to the hills |
| `Wall_Armco_…`, `Wall_Concrete_…`, `Wall_Tyres_…`, `tall_wall_…` | Guard rails and walls |
| `fence_…`, `post_…` | Fences and posts |
| `lane_decal`, `seal_decal`, `skid_decal`, `graffiti`, `startline_decal` | What's painted or worn on the road. They lie a few millimetres above it |
| `sign…`, `billboard…`, `bridge_…`, `gantry…`, `house_…`, `stand_t`, `castle` | Signs, bridges, buildings |

### The grain of the ground

`ground_grass`, `ground_bank` and `ground_forest` take their colour from the vertices. The picture in their emission slot is the grain of the ground and doesn't glow, because its strength is 0. LibreCorsa multiplies it with the colour and divides by its average (`groundDetail.mean` in the material's extras), one picture every `groundDetail.tileM` metres. If your engine doesn't, connect it yourself: the texture coordinates already fit.

In `nordschleife-web.glb` these parts have no texture coordinates, since the game works them out from the position. A strict glTF checker reports that; three.js loads the file fine.

### The forest list

`nordschleife-forest.csv.gz` has one line per plant: `kind`, position `x, y, z`, turn as a quaternion `qx, qy, qz, qw`, size `sx, sy, sz` and a colour `tint_r, tint_g, tint_b` that multiplies the texture. `kind` is the name of the model without its level: `beech_a` is `beech_a_LOD0` to `beech_a_LOD3`, `grass` is `grass0` to `grass2`.

## Data (in this repository)

| File | What it is |
| :-- | :-- |
| [`data/centreline.csv`](../data/centreline.csv) | The middle of the road every 5 m: position, longitude, latitude, altitude, width and banking |
| [`data/centreline.geojson`](../data/centreline.geojson) | The same line with the corner names. GitHub shows it on a map |
| [`data/corners.csv`](../data/corners.csv) | The 68 corners: name, place on the lap, direction, angle and radius |
| [`data/track_data.json`](../data/track_data.json) | Everything LibreCorsa needs to race here |
| [`data/circuit.json`](../data/circuit.json) | The entry for the game's circuit list |

### `track_data.json`

`samples` is the lap in steps of 5 m:

| Field | Meaning |
| :-- | :-- |
| `s` | Metres from the start line |
| `p` | Middle of the road |
| `t` | Direction of travel |
| `w` | Width of the road in metres |
| `b` | Banking, as height per metre across |
| `yProf` | Heights across the road, at the distances in `metadata.latProfileOffsets` |
| `r`, `ro` | The racing line, as a point and as metres off the middle (negative is left) |
| `roGt3` | The line for a GT3 car |
| `v`, `gas`, `brk`, `g` | Speed in km/h, throttle, brake and gear on that line in a Formula 1 car |
| `wL`, `wR` | Metres from the middle to the wall on each side |

Next to it are `turns`, `sectors`, `checkpoints`, `boundaries` (road edges and walls every 10 m), `pitLane`, `spawnGrid` (20 places) and `cameras`.
