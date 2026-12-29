# Scene spec template

*A fill-in list of what a world or set description should pin down before building, for any engine or tool. The example values came from a real-time engine; keep them as starting points and tune them to your own scale and renderer.*

Copy the block below into your scene's notes or file, replace the examples, and delete what the scene does not need. Field names are only suggestions: use whatever your loader reads. See new-world for the order in which to build each part.

## The template

```yaml
name: Lakeside cabin at dusk            # short name of the world
about: >                                # ONE sentence. Say what a painter would need to know.
  A timber cabin on a still mountain lake just after sunset, warm windows,
  cold blue air, mist on the water.     # also usable as the prompt for AI video tools

units: cm                               # all positions and sizes in centimetres...
land_units: m                           # ...except everything under "land", which is metres

land:                                   # ground shape, in METRES
  seed: 7                               # one seed for the whole shape
  calm: 300                             # gentle ground out to this distance from the middle
  reach: 1200                           # mountains take over from here
  rough: 0.5                            # how broken the ground is
  rise: 1.0                             # overall height scale
  water_height: 0                       # level of lakes and sea
  lake: true                            # water without a river
  valley: { line: [[-400,0],[0,0],[500,80]], wide: 120 }
  mountains: { high: 600, wide: 900, over: 0.4, base: 0 }
  peaks:                                # single named peaks; stand them far enough away
    - { at: [1800, -900], high: 900, wide: 1400, sides: 9, turn: 15 }
  rivers:
    - { line: [[-300,-50],[0,0]], wide: 6, speed: 0.4, deep: 1.2, bank: 2, level: 0 }
  flat_pads:                            # level ground for buildings
    - { rect: [-12, -8, 12, 8], soft: 4, y: 0.5 }
  paths:
    - { wide: 1.4, line: [[0,0],[20,6],[45,10]] }

vegetation:
  kinds: [norway spruce, norway spruce, silver birch]   # name one twice for twice as many
  from: 25                              # no trees closer than this to the middle (m)
  tree_line: 1400                       # no trees above this height (m)
  thick: 1                              # 1 = full wood
  reach: 900                            # how far out the wood goes (m)
  clearings: [[0, 0, 30]]               # [x, z, radius] in metres
  # real heights to respect: Norway spruce 15-27 m, Scots pine 14-22 m, silver birch 11-18 m,
  # English oak 11-17 m, maple 11-17 m, beech 15-23 m

ground:
  surfaces: { flat: forest floor scan, steep: rock scan, river_bed: gravel scan, stone: granite scan }
  grass: 0.9                            # a SHARE from 0 to 2; 0.9 is a full meadow, not a blade count
  litter: 0.6                           # fallen needles and leaves, same 0 to 2 share

scatter:                                # rocks, logs and plants placed by rule
  - { id: granite boulder, count: 40, near: river, within: 60, size: [0.6, 2.4], sink: 0.42, tilt: 12 }
  - { id: fallen log, count: 12, near: woods, within: 200, size: [0.8, 1.2], sink: 0.1, tilt: 4 }
  # near: river | woods | any ; sink = share under the ground (0.42 for stones)

sky:
  kind: procedural                      # or a photo HDRI
  sunset_azimuth: 250                   # degrees; where the sun goes down
  hour: 19.5                            # 0 to 24

exposure:
  outdoor: 0.56                         # 0.7 by day, 0.56 at dusk with lamps
  indoor: 0.82                          # default inside rooms
colour_balance: [0.93, 1, 1.12]         # light colour; [1.05, 1, 0.92] warm, [0.93, 1, 1.12] cold
evening: 4.5                            # how strongly lit windows and lamps stand out; 0 by day, 4.5 at dusk

weather:
  snow: 0                               # 0 to 1 on the ground
  falling_flakes: false
  haze: 1.4                             # 1 clear, 2 thick
  mist_height: 3                        # metres

realism_layers:                         # 1 = as tuned, 0 = off; ranges are what looked sane
  occlusion: 1                          # 0 to 1.5
  shadows: 1                            # 0 to 3
  glow_subsurface: 1                    # 0 to 2
  mirror: 1                             # 0 to 1.2
  caustics: 0.5                         # 0 to 1.5
  rim: 1.5                              # 0 to 3
  mist: 2                               # 0 to 4

landscape: true                         # false = nothing outside, for a room on its own

structures:                             # built by code: type, at (cm), turn (degrees), sizes
  - { type: log cabin, at: [0, 50, 0], turn: 20 }
props:                                  # models from your library
  - { model: canoe, pos: [900, 0, 400], turn: 75 }
smoke: [[120, 620, -80]]                # chimney points

rooms:                                  # for indoor exposure and room light
  - { name: main room, rect: [-500, -350, 500, 350], base: 50, height: 280 }
walls:
  - from: [-500, -350]
    to: [500, -350]
    base: 50
    height: 280
    thickness: 35                       # 30 to 45 cm
    outside: log wall
    inside: sanded pine
    openings:                           # an opening that does not fit should be refused with a reason
      - { kind: door, at: 200, width: 90, head: 210 }
      - { kind: window, at: 600, width: 140, sill: 90, head: 220 }
slabs: [floor, ceiling]                 # floors and ceilings
ceiling_lights: [[0, 320, 0]]
wall_defaults: { thickness: 35, height: 280 }
baked_light:
  box: [-520, 40, -370, 520, 340, 370]  # volume to bake room light in
  window_share: 0.6                     # share of room light that comes through windows
  daylight_name: dusk                   # name of the baked daylight to load

spots:                                  # named places so a scene can say "on the porch"
  porch: { at: [0, 60, 420], words: on the porch, inside: false }
  hearth: { at: [-300, 50, -200], words: by the fire, inside: true }
bulk:                                   # boxes a camera must not stand in
  - [-520, 0, -370, 520, 340, 370]
front: { at: [1400, 170, 1600], look: [0, 150, 0] }   # default camera place
home: porch                             # default spot for an actor
walk_start:
  pos: [800, 0, 1200]                   # on the ground
  look: [0, 150, 0]
  eye_height: 165                       # cm above the ground

shots:                                  # camera moves; acted scenes live in separate files
  - { name: arrival, from: front, to: porch, seconds: 8, lens: 35 }
  - { name: window glow, from: [600, 120, 900], to: [100, 160, 360], seconds: 6, lens: 50 }
```

## Before you build, answer these
- Can you say the whole place in the one "about" sentence?
- Which three things will people remember?
- Where does the camera go, and from which spots will the six check pictures be taken?
- Is every peak far enough away that it does not fill the sky from eye height?
- Does every building you can enter have rooms, walls with openings that fit, its own lamps and a baked light volume?
- Which ingredients are new work that the engine does not have yet? Say so plainly.
