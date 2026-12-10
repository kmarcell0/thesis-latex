# Sources to download

These 25 cited works could not be read in full from here. Save each one as
`sources/<key>.pdf` (the folder is git-ignored).

How to search: paste the query into <https://scholar.google.com>. If the
first hit has no `[PDF]` link on the right, open **"All N versions"**; an
author or university copy is often listed there. If nothing is free, open
the DOI link from the BME network or through the EISZ/VPN access, where
IEEE Xplore, Wiley, Springer, SAGE and Elsevier are usually covered.

## Books and book chapters

Only the pages that support the sentences below are needed. Chapter PDFs
or page screenshots (`sources/<key>/p123.png`) are fine.

- [x] `thrun2005probabilistic`: Chapters 1, 2, 3, 4, 9, 10, 11, 12, 13
  - Scholar: `"Probabilistic Robotics" author:thrun author:burgard author:fox`
  - Ch. 1, `02-literature-review.tex:10`: sensors are noisy and models are
    only approximations.
  - Ch. 2, `02-literature-review.tex:12-32`: the state can only be inferred,
    so it is represented probabilistically; a belief is a distribution over
    the state given all measurements and controls; the Bayes filter is
    recursive thanks to the Markov assumption; prediction grows the
    uncertainty and correction usually reduces it (Bayes filter equations).
  - Ch. 3, `02-literature-review.tex:48, 56, 64, 85, 259`: a Gaussian is
    fully described by mean and covariance; the Kalman gain is the optimal
    weighting under linear-Gaussian assumptions; the EKF linearizes with
    first-order Taylor expansions; notation with R_t = process noise and
    Q_t = measurement noise; a single Gaussian holds only one hypothesis.
  - Ch. 4, `02-literature-review.tex:286`: a particle filter can represent
    non-Gaussian, multimodal beliefs.
  - Ch. 9, `02-literature-review.tex:190`: each occupancy-grid cell stores
    the probability that it is occupied.
  - Ch. 10, `02-literature-review.tex:133, 207, 240, 261`: online vs full
    SLAM; the EKF-SLAM covariance has (3+2N)^2 entries; the data
    association problem; the banana-shaped range-bearing uncertainty is
    only approximated by a Gaussian.
  - Ch. 11, `02-literature-review.tex:312`: graph SLAM (nodes, edges as
    soft constraints, nonlinear least squares).
  - Ch. 12, `02-literature-review.tex:300, 303`: the information matrix is
    nearly sparse in SLAM; SEIF sparsification gives near-constant-time
    updates but makes the filter overconfident.
  - Ch. 13, `02-literature-review.tex:288`: a whole map is too large a
    state to cover with particles.
  - Also `symbols.tex:8`: the symbols follow Thrun's notation.
- [ ] `barshalom2001estimation`: Kalman filter and consistency chapters
  - Scholar: `"Estimation with Applications to Tracking and Navigation" author:bar-shalom`
  - DOI: 10.1002/0471221279
  - `02-literature-review.tex:215`, `06-evaluation.tex:153`: a filter is
    consistent when its errors have zero mean and its covariance matches
    the actual errors.
  - `03-system-design.tex:644`: the Joseph-form covariance update keeps the
    covariance symmetric and positive definite despite rounding errors.
  - `06-evaluation.tex:158`: NEES measures consistency.
  - `06-evaluation.tex:220`: NIS tests consistency with the measurements
    alone (so it is usable without ground truth).
- [ ] `groves2013principles` (only online Appendix C, history, saved; the
  book is still needed): GNSS error sources, INS/GNSS integration,
  frame conversions
  - Scholar: `"Principles of GNSS, Inertial, and Multisensor Integrated Navigation Systems" author:groves`
  - `02-literature-review.tex:328`: standalone GNSS has an error of a few
    metres, mainly from the atmosphere, satellite clocks and orbits, and
    multipath.
  - `02-literature-review.tex:358`: GNSS is combined with an IMU because the
    IMU is fast and self-contained while GNSS has no long-term drift.
  - `02-literature-review.tex:363`: loose coupling is simpler and works with
    off-the-shelf receivers; tight coupling still helps with fewer than four
    satellites.
  - `03-system-design.tex:403`: geodetic to ECEF, then the difference from
    the reference point is rotated into ENU.
- [ ] `fossen2021handbook`: vessel dynamics and LOS guidance chapters
  - Scholar: `"Handbook of Marine Craft Hydrodynamics and Motion Control" author:fossen`
  - DOI: 10.1002/9781119575016
  - `03-system-design.tex:416`: a dynamic model needs mass, added mass, drag
    and thrust.
  - `04-simulation-environment.tex:417`: line-of-sight guidance, steering
    towards a point a fixed lookahead distance ahead of the projection onto
    the current path segment.
- [ ] `teunissen2017springer`: RTK / ambiguity resolution chapter
  - Scholar: `"Springer Handbook of Global Navigation Satellite Systems" author:teunissen`
  - DOI: 10.1007/978-3-319-42928-1
  - `02-literature-review.tex:348`: the rover resolves the integer number of
    carrier wavelengths (ambiguity).
  - `02-literature-review.tex:354`: when the correction link or the satellite
    signals are lost, the receiver falls back to float or standalone mode.
- [ ] `giorgi2017attitude`: Ch. 27 of the handbook above
  - Scholar: `"Attitude Determination" author:giorgi "Global Navigation Satellite Systems"`
  - DOI: 10.1007/978-3-319-42928-1_27
  - `02-literature-review.tex:335`: heading is computed from the baseline
    vector between two antennas, measured with the carrier phase.
- [ ] `stachniss2016simultaneous`
  - Scholar: `"Simultaneous Localization and Mapping" author:stachniss "Springer Handbook of Robotics"`
  - DOI: 10.1007/978-3-319-32552-1_46
  - `02-literature-review.tex:127`: the chicken-and-egg problem: an
    accurate position is needed for mapping and an accurate map for
    localization (introduction of the chapter).
- [ ] `schmidt1966application`
  - Scholar: `"Application of State-Space Methods to Navigation Problems" author:schmidt`
  - `06-evaluation.tex:583`: the Schmidt ("consider") update: zeroing the
    gain rows of some states so that they are not updated.

## Journal and conference papers

- [x] `bailey2006simultaneous`
  - Scholar: `"Simultaneous localization and mapping (SLAM): part II" author:bailey`
  - DOI: 10.1109/MRA.2006.1678144
- [x] `bailey2006consistency`
  - Scholar: `"Consistency of the EKF-SLAM Algorithm" author:bailey`
  - DOI: 10.1109/IROS.2006.281644
- [x] `bingham2019toward`
  - Scholar: `"Toward Maritime Robotic Simulation in Gazebo" author:bingham`
  - DOI: 10.23919/OCEANS40490.2019.8962724
- [x] `bovcon2022wasr`
  - Scholar: `"WaSR" "Water Segmentation and Refinement" author:bovcon`
  - DOI: 10.1109/TCYB.2021.3085856
- [x] `clunie2021development`
  - Scholar: `"Development of a Perception System for an Autonomous Surface Vehicle" author:clunie`
  - DOI: 10.1109/ICRA48506.2021.9561275
- [x] `dissanayake2001solution`
  - Scholar: `"A solution to the simultaneous localization and map building" author:dissanayake`
  - DOI: 10.1109/70.938381
- [x] `gade2016seven`
  - Scholar: `"The Seven Ways to Find Heading" author:gade`
  - DOI: 10.1017/S0373463316000096
- [x] `han2015precision`
  - Scholar: `"Precision navigation and mapping under bridges with an unmanned surface vehicle"`
  - DOI: 10.1007/s10514-015-9419-2
- [x] `huang2010observability`
  - Scholar: `"Observability-based Rules for Designing Consistent EKF SLAM Estimators" author:huang`
  - DOI: 10.1177/0278364909353640
- [ ] `kalman1960new`
  - Scholar: `"A New Approach to Linear Filtering and Prediction Problems" author:kalman`
  - DOI: 10.1115/1.3662552
- [x] `koenig2004design`
  - Scholar: `"Design and use paradigms for Gazebo" author:koenig`
  - DOI: 10.1109/IROS.2004.1389727
- [x] `liu2016unmanned`
  - Scholar: `"Unmanned surface vehicles: An overview of developments and challenges" author:liu`
  - DOI: 10.1016/j.arcontrol.2016.04.018
- [x] `neira2001data`
  - Scholar: `"Data association in stochastic mapping using the joint compatibility test" author:neira`
  - DOI: 10.1109/70.976019
- [x] `thompson2019efficient`
  - Scholar: `"Efficient LiDAR-Based Object Segmentation and Mapping for Maritime Environments"`
  - DOI: 10.1109/JOE.2019.2898762
- [x] `vanloan1978computing`
  - Scholar: `"Computing integrals involving the matrix exponential" author:"van loan"`
  - DOI: 10.1109/TAC.1978.1101743

## Free documents (not on Scholar; download directly)

- [ ] `nga2014wgs84`: NGA.STND.0036 / TR8350.2, version 1.0.0 (8 July 2014)
  - Google: `"World Geodetic System 1984" "Its Definition and Relationships with Local Geodetic Systems" NGA.STND.0036 pdf`
  - Official page: <https://nsgreg.nga.mil/doc/view?i=4085>
- [ ] `unicore_um982`: UM982 product brief
  - Google: `Unicore UM982 product brief pdf`
  - Link in the bib: <https://en.unicore.com/uploads/file/UM982_Product_Brief_En_mail.pdf>
