# How it was built

![Laser survey, model and finished circuit at Adenauer Forst](../media/laser-to-circuit.jpg)

Rhineland-Palatinate, the German state the circuit is in, gives its survey data away. A plane flew over the Eifel in March 2025 and measured the ground with a laser, before the trees had leaves. That's what this circuit is made of.

**The road.** The laser points along the lap became a height map in steps of 25 cm along the road and 10 cm across. The bumps, crests and cambers you feel are the measured ones. The bridges were measured apart, because the survey files them as buildings.

**The kerbs.** Each kerb was found three ways: red and white in the aerial photo, light and dark in the laser's reflection, and the raised edge in its heights. Their profile is what the laser saw. For what was rebuilt since the flight I went by videos of a track walk in January 2026 and of a lap in summer 2026.

**Rails and fences.** Guard rails, posts, fences and tyre walls stand on lines traced from the laser points and the photo.

**The forest.** Every tree within about 60 m of the road stands where the laser saw a crown, at its height. Because the flight was in winter, crowns that hid the ground had to be conifers. The rest are beech, oak and birch. The tree models are made by my scripts.

**The ground.** Beyond the verges it's the state's height model with the aerial photo on top, so the hills on the horizon are the real ones.

**The buildings** are the state's building shapes with simple walls and roofs.

Scripts put all of this together, so the whole circuit can be built again after a change. They're not in here yet. They need cleaning up before anyone but me can run them.

## What isn't right yet

- A stretch of guard rail on the left between Bergwerk and Kesselchen stands about 80 cm too far out.
- One emergency board is missing.
- A few kerbs that lie in the shade on the photo may be a little too long or too short.
- Buildings are plain boxes with roofs.

If you know the place and see something else, open an issue with the kilometre and a photo you took yourself.
