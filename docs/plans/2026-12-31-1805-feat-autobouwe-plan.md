---
title: Autobouwe, a wash and workshop for big work vehicles
type: feat
date: 2026-12-31
artifact_contract: ce-unified-plan/v1
artifact_readiness: implementation-ready
product_contract_source: ce-brainstorm
---

# Autobouwe

## Goal Capsule

A realistic 3D game for a child of 7 or 8, by the owner's choice one level. You drive a big work vehicle through city and country, it gets filthy, you wash it
by hand and rebuild it: tyres, paint, lamps, tools. The models come first, one at a time and judged by the owner, then the world.

## Product Contract

### Requirements

- R1. Drive, find money, come back dirty, wash, buy parts, drive again. There is no other goal.
- R2. Six large vehicles, realistic, of the made-up maker Aron: tractor, tipper lorry, combine, wheel loader, excavator, and a
  compact CK2640 H (asked for by the owner in place of the crane). Left and right change the vehicle.
- R3. One funny baby tractor besides, called Little E. It follows the large one and pulls it out when it is stuck.
- R4. Every vehicle can really be changed: tyres, rims, paint, lamps, tools.
- R5. Washing is done by hand: spray, foam, brush.
- R6. The terrain is free to roam, with city on one side of the wash and nature on the other. Each makes its own dirt.
- R7. Tyres decide where you can go. Stuck means pulled out for free: nobody can lose, and no money is taken.
- R8. Buying asks for a plus or minus sum in whole euros, up to about 100. A wrong answer shows the sum in coins and may be tried again.
- R9. All text is Dutch and short. A hard word (velg, profiel, laadbak) always stands beside its picture.
- R10. It works with a finger on an iPad and with keys and mouse on a computer, both from the start.

### Order

1. The tractor in a viewer where it can be turned and rebuilt, until the owner likes it.
2. The other vehicles and the baby tractor, each in the same viewer.
3. A small piece of mud and the wash, with the tractor, tried on a real iPad.
4. City and nature.

### Scope Boundaries

No customers, jobs, courses, levels, losing or second player.

### Assumptions

R5, the second half of R8, and what the baby tractor does were proposed to the owner, who has not said yes or no to each.

### Risks

- Six realistic machines and a large terrain may be too much for an iPad. No frame rate has been measured.
- ORC BLOOD has no driving of its own. It has walkers, ramps and heightfields.

## Planning Contract

### Decisions

- KTD1. **Two places, one state.** `game.blood` holds the mode: the workshop (as it is), driving, and the shop as a panel over the
  workshop. Driving into the yard brings the vehicle back to the workshop. Nothing in the world knows of the workshop.
- KTD2. **Files that don't overlap**, so that they can be built side by side: `world.blood`, `drive.blood`, `shop.blood`, and
  `fleet.blood` with `game.blood`. They meet only in the signatures below.
- KTD3. **One finger drives.** The engine gives a game one pointer, so no pair of pedals: a finger that is held is a stick,
  up for faster and to the side for steering, from where it came down. Keys do the same. (Reject: thumb buttons for gas and wheel,
  which need two fingers at once.)
- KTD4. **The ground says all.** `ground(x, z)` gives what one drives on. Grip, dirt, spray and sound follow from it and the tyre.
- KTD5. **Coins come back** on each trip, so that nobody runs out of money.
- KTD6. **One sum for each purchase**, minus (money less price) and plus (part and fitting) by turns, three answers to choose from.
  A wrong one is taken away, and coins show the sum. No timer and no price for a mistake.

### Signatures

World: metres, +y up, the vehicles look to -z. The workshop's yard is x -11 to 11, z -9 to 13, flat at height 0. City on the
+x side, nature on the -x side, a road from the yard at (0, -9) to -z. The land is about 360 m a side.

```
// world.blood
pub enum Ground { Yard, Road, Grass, Field, Mud, Water, Dust, Sand }      // derives Copy, Eq, Show
pub fn height(x: f32, z: f32) -> f32
pub fn ground(x: f32, z: f32) -> Ground
pub fn is_home(at: kit.Vec3) -> bool
pub struct Wall { pub at: kit.Vec3, pub half: kit.Vec3, pub yaw: f32 }     // a box one can't drive through
pub fn walls() -> Vec<Wall>
pub struct Coin { pub at: kit.Vec3, pub euros: u32 }
pub fn coins() -> Vec<Coin>                                               // about 60, of 1, 2, 5 and 10 euros
pub fn world_meshes() -> Vec<kit.Mesh>
pub fn world_draw(mut p: kit.Picture, first: u32, clock: f32)              // first: number of world_meshes()[0] among .Own shapes; skips what is far from p.camera
pub fn coin_draw(mut p: kit.Picture, first: u32, c: Coin, clock: f32)

// drive.blood
pub struct Body { pub half_wide: f32, pub ahead: f32, pub behind: f32, pub base: f32, pub quick: f32 }   // metres; base: between the axles; quick: top speed m/s
pub struct Drive { pub at: kit.Vec3, pub yaw: f32, pub speed: f32, pub steer: f32, pub rolled: f32, .. }
pub fn drive_from(at: kit.Vec3, yaw: f32) -> Drive
pub fn wants(mut d: Drive, i: kit.Input, click: u32, keys: [u32; 4]) -> (f32, f32)     // gas -1..1, wheel -1..1; keys: ahead, back, left, right
pub fn Drive.step(mut d: Drive, body: Body, gas: f32, wheel: f32, grip: f32, walls: [Wall])
pub fn Drive.turn(d: Drive, between: f32) -> kit.Turn                       // yaw with the slope of the land
pub fn Drive.place(d: Drive, between: f32) -> kit.Vec3
pub fn Drive.camera(d: Drive, body: Body, between: f32) -> kit.Camera
pub struct Friend { .. }                                                  // Little E: follows, comes to pull when stuck
pub fn Friend.step(mut f: Friend, mut d: Drive, body: Body)                // pulls d out when d has been stuck for 1.5 s
pub fn Friend.place / Friend.turn (f, between)
pub fn Friend.rope(f, d, body, between) -> Option<(kit.Vec3, kit.Vec3)>
pub fn Friend.says(f) -> Option<str>
fn grip_of(on: Ground, tyre: u32) -> f32                                  // tyre: 0 field, 1 road, 2 mud, 3 double

// shop.blood
pub struct Item { pub car: u32, pub part: u32, pub choice: u32 }          // derives Copy, Eq
pub struct Shop { pub money: u32, .. }
pub fn shop_new() -> Shop                                                 // 40 euros to begin with
pub fn price(i: Item) -> u32                                              // 0: free. choice 0 is always owned
pub fn Shop.owns(s, i: Item) -> bool
pub fn Shop.offer(mut s, i: Item, name: str, clock: u32)                    // opens the panel
pub fn Shop.is_open(s) -> bool
pub fn Shop.step(mut s, i: kit.Input, click: u32, clock: u32, mut sound: kit.Sound) -> Option<Item>    // what was bought in this step
pub fn Shop.draw(s, mut p: kit.Picture, clock: u32)
pub fn Shop.save(s) -> str ; pub fn shop_load(text: str) -> Shop           // never trusts the text
```

### Units

- U1. **World** (`game/world.blood`, `game/world_tests.blood`). City: streets, houses, a school, shops, a building site with dust,
  street lamps, trees. Nature: fields, wood, a brook with a ford, mud pools, hills, a farm. Verified by tests (yard flat, home,
  coins reachable and not in walls) and pictures.
- U2. **Driving** (`game/drive.blood`, `game/drive_tests.blood`). Heavy but obedient, no tipping over, slides along walls, stuck
  in mud with little grip, pulled out by Little E. Verified by tests of each.
- U3. **Shop** (`game/shop.blood`, `game/shop_tests.blood`). Sums right for all prices, never over 100, never negative, three
  different answers with one right. Not enough money says how much is missing. Verified by tests and a picture.
- U4. **Fleet** (`game/fleet.blood`, `game/dirt.blood`, `art/`). Seven vehicles, each with parts, wheels, mud and options.
- U5. **The loop** (`game/game.blood`, `plays/`). Modes, coins, dirt from the ground, sounds, saving, and a kept play that
  drives out, finds a coin, comes back dirty, washes, and buys tyres with a right answer. Depends on U1 to U4.

### Verification

`node bin/stack.mjs orc autobouwe check`, the kept plays, `npm run build -- autobouwe`, pictures of each place and vehicle, and
the one-page build under 32 MB. Not to be verified here: frame rate on an iPad, sound by ear, a child playing.

### Definition of done

R1 can be played round and round from the artifact, on this branch and in the same pull request, with checks green.
