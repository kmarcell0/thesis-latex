# Thesis to-do list (2026-11-30)

From the text sweep after commit d01cb2e (Ch. 6 figures, Ch. 3 bias fix).
Line numbers are as of that commit and will drift. Item letters (A.8, B.5,
...) refer to the master-plan audit (memory: thesis-vs-master-plan).

## Status

- [x] 1. Figure fixes in docker-sym
- [x] 2. Fair map RMSE in Metrics (B.5)
- [x] 3. Appendices B and C
- [x] 4. 95 % intervals in the Ch. 6 tables
- [x] 5. Ch. 1 problem statement, objectives, cameras
- [x] 6. Ch. 2 stubs and TODOs
- [x] 7. Small factual items (A.8, B.7, A.10)
- [ ] 8. Ch. 3 EKF-SLAM Formulation note
- [x] 9. Keep-or-drop decisions

Done 2026-11-30 (second pass): items 1-7. Notes:
- 4: res_*.tex hold +- std, not the 95 % interval; the intervals
  (2.01 s / sqrt(50)) were computed from settings.csv and added to the main
  error columns of every Ch. 6 study table. Two cells were mis-rounded and
  fixed (GNSS 30 s lap 2 pos 1.18; moving buoys r0 map 1.17).
- 3: App. B tables are copied to tables/appendix-b-parameters/ (like the
  figures); recopy after rerunning thesis_outputs. App. C has a REVIEW on
  whether to give the repository URL.
- 6: Ch. 2 was already written; the stale outline TODOs were removed. Left:
  two citation checks (reading list A3, A5) and a REVIEW on a SLAM history.
- 9 (agreed with Marcell): dropped the earlier-recordings sentence, the
  per-bin ANEES, heading and outage time-plot FIXMEs and fig01's mixed
  panel. First sighting is given as numbers, and they changed the claim:
  with RTK fixed the pose error at first sighting and the final landmark
  error are of equal size (1.12 / 1.08 cm) but uncorrelated (0.04 / 0.09);
  in RTK float the correlation is 0.60 / 0.65. Script:
  docker-sym ws/data/scratch/first_sight.py.

## Items

1. **Figure fixes** (`docker-sym/ws/src/asv_eval/asv_eval/thesis_figures.py`,
   then rerun `thesis_outputs` and copy the PDFs):
   - fig07 legend "fair (D40 a)" and the stray "-10^0" tick on the middle
     (spurious) axis.
   - fig10 legend "with q_m (M6.2f-c)".
   - fig04 panel titles show config names (`det_mid360_corr`,
     `matched_slow`); fig03 titles show `rtk_fixed`, `out30_lap1`.
   - FIXMEs at these spots in Ch. 6.
2. **Fair map RMSE (B.5):** used in fig07, fig08 and the detector text but
   not defined in Metrics. Add one paragraph there (each matched buoy scored
   on its most-sighted same-colour landmark within 0.4 m, D40 a), then give
   the numbers at Ch. 6 ~795 (k5 11.7, abs2 9.2 cm vs 10.7, 7.5) and ~1063
   (merging). Then shorten the fig07 caption to a reference.
3. **Appendices:** App. B can `\input` the generated
   `ws/data/thesis/tables/appb_*.tex` (preamble needs `booktabs` and
   `longtable`); FIXME at Ch. 5 ~678. App. C still has no repository
   overview (B.4).
4. **Ch. 6 ~593:** tables give means only; the 95 % intervals are in
   `ws/data/thesis/tables/res_*.tex`.
5. **Ch. 1:** problem statement (~51) and objectives list (~74) are empty;
   "two cameras" at ~38 vs one stereo camera (A.11).
6. **Ch. 2:** 12 TODOs, section stubs at ~8, ~210, ~299, ~383; the
   largest unwritten block.
7. **Small factual items:**
   - A.8: Ch. 6 ~174-175 says computing time is not measured, but replay
     wall time was (nominal 4.70 -> 4.89 s). Reword to "the cost of the
     filter on the boat computer is not measured".
   - B.7: Ch. 3 ~108 comment lists wave gains 0/0.1/0.3; the study used
     0.5 as well. Roll/pitch at 0.5 (1.44 / 2.17 deg) are in Ch. 6 Waves.
   - A.10: Ch. 4 ~267-269 says Gazebo noise is off "for all sensors";
     camera pixel noise stays on.
8. **Ch. 3 ~854:** Marcell's own note on EKF-SLAM Formulation ("TODO
   understand this"); offer a walk-through of the section.
9. **Keep or drop (decide):**
   - earlier recordings (Ch. 6 ~414)
   - per-bin ANEES figure, kappa_G vs states (~477)
   - first-sighting error plot (~554)
   - heading error over time and the 60 s outage time plots (~546, ~672)
   - fig01's `mixed` panel, which repeats Ch. 4 Figure fig:courses (~316)
