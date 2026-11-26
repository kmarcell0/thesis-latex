# Thesis de-duplication plan

Written 2026-11-22 from the state of chapters 01–07 at commit 93a12bc (plus
uncommitted edits to chapters 02, 03, 04, 06, 07). Line numbers refer to that
state and will drift as text is edited.

Goal: explain each topic once, in the section that owns it, and replace the
repeats with a `\ref`.

Rule (from the Ch 4 header comment): Ch 3 = what the **estimator** assumes,
Ch 4 = what the **simulator** generates. A datasheet number, seed, Hz rate or
file name goes in Ch 4/5; "the filter expects…" goes in Ch 3. In Ch 2,
sections 2.1–2.6 state facts and only 2.8 draws conclusions.

## Outline

**Ch 1 Introduction**
- 1.1 Motivation: why ASVs, the team's plans, RoboBoat as a starting point,
  the catamaran and its sensors, focus on localization and mapping.
- 1.2 Problem Statement: GNSS error with/without RTK, GNSS doesn't map buoys,
  perception problems on water, gap in RoboBoat reports, research question.
- 1.3, 1.4: empty.

**Ch 2 Literature Review**
- 2.1 Probabilistic State Estimation: Bayes, KF, EKF, notation table; heading
  uncertainty → EKF overconfidence; why EKF; short UKF/particle filter look.
- 2.2 The SLAM Problem: chicken-and-egg, online vs full SLAM, joint
  covariance, convergence (pose error at first observation is a floor for map
  error), map types.
- 2.3 EKF-SLAM and Its Limitations: state 3+2N, quadratic cost, fine for tens
  of buoys. Consistency and data association still placeholders.
- 2.4 Alternative Approaches: UKF-SLAM, FastSLAM, information filter, graph.
- 2.5 GNSS-Aided Navigation: standalone, dual-antenna heading, RTK fixed/float,
  loose vs tight coupling, why GNSS helps SLAM.
- 2.6 Perception for Surface Vehicles: water effects, LiDAR pipeline, camera
  classification, LiDAR–camera fusion.
- 2.7 State of Practice in RoboBoat: 258 TDRs; hulls, sensors, GNSS vs SLAM,
  outliers, gap.
- 2.8 Method Selection: feature map, online SLAM, EKF over alternatives, GNSS.

**Ch 3 System Design**
- 3.1 Assumptions
  - 3.1.1 Planar Motion: pose, angles figure, tilt error numbers, LiDAR
    levelling equations.
  - 3.1.2 Static Landmarks: buoys as 2D points, cluster-centre bias, static.
  - 3.1.3 Local Flat-Earth Frame: ENU, reference point, curvature error.
  - 3.1.4 Rigid Mounting / Extrinsics: which offsets matter, baseline,
    heading-offset sensitivity.
  - 3.1.5 Common Time Base: sim clock, RTF, IMU 200→250 Hz, queue, real-boat
    delays.
  - 3.1.6 Sensor Noise Model: gyro bias and slow GNSS error in state,
    NEES/ANEES, white-only reference, noise sweep.
  - 3.1.7 GNSS Availability / Heading Observability: nominal RTK + heading,
    open sky, heading keeps EKF near-linear, outage experiments, RTK link loss.
  - 3.1.8 Landmark Detection / Data Association: detection format, colour +
    Mahalanobis gate, close pairs, simulated vs LiDAR detector, colour from
    true map.
  - 3.1.9 Map Size: 6+2N, update cost, map doesn't grow, cost not measured.
  - 3.1.10 Environment: sheltered lake, wind/current irrelevant, wave numbers,
    water effects left out.
- 3.2 Sensor Configuration: one rough paragraph.
- 3.3–3.7: empty, TODO notes only.

**Ch 4 Simulation Environment**
- 4.1 Toolchain: Gazebo, ROS 2, VRX, 4 ms step, RTF 0.85, packages,
  record/replay, Docker.
- 4.2 World and Course Layout: big/mixed, buoy table, ranges, close pairs,
  reference point, ENU.
- 4.3 Vehicle and Sensor Models: vehicle, asv.yaml generator, sensor table,
  LiDAR variants, Gazebo sensor limits (no water returns, IMU 250 Hz).
- 4.4 Sensor Error Models: Gauss–Markov, IMU, GNSS modes, GNSS
  velocity/heading, LiDAR noise, seeds and verification.
- 4.5 Simulated Buoy Detector: equation, colour rule, misses/false alarms,
  per-LiDAR tables, "optimistic" caveat.
- 4.6 Vehicle Guidance: ground-truth steering, LOS follower, route, manoeuvres.
- 4.7 Ground Truth, Timing, Recording: interpolation, sim time and queue
  order, recording profiles, replay and run folders.
- 4.8, 4.9: empty, TODO notes only.

**Ch 5, Ch 7:** empty. **Ch 6:** only 6.1.1 NEES/ANEES written.

## Overlap table

| # | Topic | Appears in | Keep in | Elsewhere → pointer | Why |
|---|---|---|---|---|---|
| 1 | Heading uncertainty → EKF overconfidence / linearization | 02:167-185, 02:350-352, 02:659-660, 03:72-76, 03:410-415 | 2.1 | 2.4 UKF, 2.8, 3.1.7: one clause + ref | Same argument four times. Ch 3 only says "measured heading keeps it small (§2.1)". |
| 2 | UKF and particle filter introduced | 02:187-202 and 02:337-378 | 2.4 | Cut 2.1 paragraph to one sentence | 2.1 says "discussed further in 2.4" then previews 2.4 in full. |
| 3 | Pose error at first observation is a floor for map error → GNSS | 02:272-285, 02:488-494, 02:669-672 | 2.2 | 2.5 and 2.8: one line + ref | Nearly verbatim repeat. |
| 4 | Quadratic cost, only tens of buoys | 02:308-318, 02:652-655, 03:507-525 | 2.3 | 2.8 one clause; 3.1.9 keeps only 6+2N and update cost | All three explain why the cost is acceptable. |
| 5 | Online vs full SLAM choice | 02:240-249, 02:645-646 | 2.8 | Cut the justification in 2.2 | Also resolves FIXME at 02:246. |
| 6 | Feature-based map choice | 02:296-297, 02:640-644 | 2.8 | Cut from 2.2 | 2.2 should only describe map types. |
| 7 | Graph-SLAM complexity | 02:436-440, 02:661-663 | 2.4 | 2.8: "too complex (§2.4)" | Same component list twice. |
| 8 | Open lake, open sky, few outages | 02:672-675, 03:96-99, 03:405-408, 03:549-551 | 3.1.10 | Rest: ref | Four places, two carry the same TODO. |
| 9 | RTK fixed/float, fallback, link loss | 01:53-56, 02:466-477, 03:434-439 | 2.5 | Drop last paragraph of 3.1.7 or ref; Ch 1 may stay short | Background belongs in Ch 2. |
| 10 | Heading 0.1°/1 m → 0.06° at 1.66 m | 02:459-461, 03:399-401, 04:391-393 | 4.4 (value), 2.5 (principle) | 3.1.7: ref | Simulator parameter. |
| 11 | Antenna placement and baseline | 03:270-274, 04:190-193 | 4.3 (add mounting table, FIXME 04:188) | 3.1.4 keeps only offset sensitivity | Twice, same FIXME in both. |
| 12 | Extrinsics match via asv.yaml | 03:278-279, 04:172-180 | 4.3 | 3.1.4: one line | — |
| 13 | Reference point coordinates | 03:235-238, 04:148-154 | 4.2 | 3.1.3 keeps only lever-arm reason | — |
| 14 | Sim clock and real-time factor | 03:296-301, 04:41-45, 04:588-594 | 4.7 Time | 3.1.5 keeps assumption + real-boat paragraph | RTF quoted three times. |
| 15 | IMU 200→250 Hz story | 03:303-308, 04:272-277 | 4.3 Gazebo limits | 3.1.5: ref | Flagged by REVIEW at 03:309. |
| 16 | GNSS velocity one epoch late | 03:313-316, 04:379-384 | 4.4 | 3.1.5: "e.g. GNSS velocity (§4.4)" | — |
| 17 | Measurement queue | 03:316-319, 04:594-598, Ch 5 | Ch 5 Integration | Ch 3 and Ch 4: ref | Implementation detail. |
| 18 | Levelling equations, accel-bias tilt | 03:123-160, 02:518-521 | Ch 5 LiDAR processing | 3.1.1 keeps "filter gets r,β in level frame" + tilt cost | ~40 lines of detector code in an assumption (REVIEW at 03:162). |
| 19 | Detection = (r, β, colour) in level frame | 03:123-126, 03:445-448, 04:434-436, 02:550-553 | 3.1.8 | Rest: ref | Defined four times. |
| 20 | Cluster-centre bias towards boat | 03:178-185, 03:484-486, 04:461-464 | Ch 5 LiDAR (measured), 4.5 (c-term) | 3.1.2: drop | Detector property, not a static-buoy point. |
| 21 | Simulated detector matches filter → optimistic | 03:474-481, 04:491-495 | 4.5 | 3.1.8: one sentence + ref | — |
| 22 | Colour from true map / no camera | 03:490-503, 04:194-200, 04:441, 04:466-470, 02:550-553 | 4.5 (sim), Ch 5 (LiDAR detector) | 3.1.8 keeps only the limitation (false alarms can't create landmarks); 4.3, 2.6: ref | Five places say "camera not simulated". |
| 23 | Data association procedure | 03:453-463, 3.7 notes | 3.7 | 3.1.8: "correspondences unknown, colour-gated (§3.7)" | 3.1.8 already describes it. |
| 24 | Close buoy pairs 0.8–4.0 m | 03:469-471, 04:134-137 | 4.2 | 3.1.8: ref | — |
| 25 | NEES/ANEES explained | 03:368-379, 06:13-58 | 6.1.1 | 3.1.6: one sentence | Mini definition in Ch 3. |
| 26 | "Overconfident" defined | 02:169-170, 06:16-19 | 2.1 | Ch 6 already refs; drop re-explanation | — |
| 27 | Noise sweep ×2/×5, outage schedule | 03:388-392, 03:421-432, 4.8 TODO, Ch 6 TODO | 4.8 (profiles), 6.2 (scenarios) | 3.1.6, 3.1.7: "broken on purpose in §6.x" | Experiment design in Ch 3. |
| 28 | Outage behaviour (hold velocity, growing uncertainty) | 03:428-432, 03:568-570, 3.4 notes | 3.4 Observation Models | 3.1.7, 3.1.10: ref | — |
| 29 | Kinematic model ⇒ wind/current irrelevant | 03:560-570 | 3.3 Motion Model | 3.1.10: one line | Property of the motion model. |
| 30 | Wave amplitudes | 03:575-581, 4.8 TODO, REVIEW 03:107 | 4.8 (table) | 3.1.10, 3.1.1: ref | — |
| 31 | Water effects missing in sim | 02:505-521, 03:585-598, 04:269-270, 4.9 TODO | 4.9 (missing), 2.6 (physics) | 3.1.10 keeps "tested indirectly by detector sweeps"; drop 4.3 sentence | Four places. |
| 32 | Datasheet noise not validated | 03:381-387, 04:288-290, 04:424-427 | 4.4 Verification | 3.1.6: one clause | — |
| 33 | LiDAR = position, camera = class, stereo limits | 02:536-553, 03:606-610 | 3.2 (choice), 2.6 (evidence) | Drop "This thesis follows the same split..." at 02:550 or make it a forward ref | — |

## Contradictions to fix

- 04:310-313 says the slow GNSS error is *not* in the filter state; 3.1.6 says
  it is (FIXME there).
- 03:217 mentions "vessels" on the course; Ch 4 has none.

## Priorities

1. **3.1 Assumptions** (~600 lines) carries content from five other chapters.
   Apply the REVIEW template (assumption → justification → where tested) and
   point elsewhere (rows 14–31). Expected cut ~40–50%. Biggest single cut:
   levelling block 03:123-160 → Ch 5.
2. **Ch 2** repeats its own arguments, mainly heading/linearization (rows
   1–7). Facts in 2.1–2.6, conclusions only in 2.8.
3. **Empty sections** (3.3–3.7, 4.8, 4.9, Ch 5): decide ownership from this
   table before filling them, so duplicates don't come back.

## Status

- [ ] Ch 2 (rows 1–7, 9, 26, 33)
- [ ] Ch 3.1 (rows 8, 10–25, 27–32)
- [ ] Ch 4 (rows 11, 13–15, 22, 31, contradiction at 04:310)
