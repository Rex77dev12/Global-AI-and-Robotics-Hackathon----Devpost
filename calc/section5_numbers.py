"""Recompute every number in Section V of the LANTERN report.

Every input below is either a cited value or an estimate, and is labelled as such.
Run: python3 calc/section5_numbers.py
"""
import math

print("== V-A. Reachable area (upper bound, straight-line) ==")
walk_mps = 1.0        # ESTIMATE: average progress of a walking child incl. stops
car_kmh = 30.0        # ESTIMATE: average urban vehicle speed incl. signals
for minutes in (15, 30, 60, 120):
    r_walk = walk_mps * 60 * minutes / 1000          # km
    r_car = car_kmh * minutes / 60                     # km
    print(f"t={minutes:4d} min  walk r={r_walk:5.2f} km area={math.pi*r_walk**2:8.2f} km^2"
          f"   car r={r_car:5.1f} km area={math.pi*r_car**2:9.1f} km^2")

print("\n== V-B. Base-rate problem for a single match ==")
cams = 500            # ESTIMATE: cameras whose footage arrives in the first 2 h
tracks_per_cam_h = 300  # ESTIMATE: person tracks per camera-hour on busy streets
window_h = 2
recall = 0.90         # ESTIMATE: target operating point, to be measured (Sec. IV)
fpr = 0.005           # ESTIMATE: false-positive rate per track at that recall
tracks = cams * tracks_per_cam_h * window_h
false_flags = (tracks - 1) * fpr
precision = recall / (recall + false_flags)
review_s = 15         # ESTIMATE: seconds a reviewer needs per candidate
reviewer_h = false_flags * review_s / 3600
print(f"tracks={tracks}  false flags={false_flags:.0f}  precision of one flag={precision:.2e}")
print(f"review load={reviewer_h:.2f} reviewer-hours")
reviewers, per_min = 4, 4   # ESTIMATE: team size and review rate
print(f"review capacity={reviewers*per_min*60} candidates/hour")

print("\n== V-C. Pixel density vs distance (IEC 62676-4 thresholds) ==")
h_px = 1920           # ESTIMATE: common 1080p sensor, horizontal pixels
hfov_deg = 90         # ESTIMATE: wide-angle street camera
k = h_px / (2 * math.tan(math.radians(hfov_deg / 2)))   # px/m = k / d
for name, ppm in (("Detection", 25), ("Observation", 63), ("Recognition", 125), ("Identification", 250)):
    print(f"{name:15s} {ppm:4d} px/m  -> max distance {k/ppm:5.2f} m")
child_h = 1.2         # ESTIMATE: standing height of a young school-age child
d = 20
print(f"child at {d} m: {k/d:.0f} px/m, about {k/d*child_h:.0f} px tall")

print("\n== V-D. Bandwidth: central streaming vs edge candidates ==")
all_cams = 2000       # ESTIMATE: cameras in the federation
mbps = 4.0            # ESTIMATE: one 1080p H.264 stream
prefilter = 0.005     # ESTIMATE: share of tracks the edge sends up
crop_kb = 50          # ESTIMATE: one JPEG crop plus metadata
central = all_cams * mbps
crops_h = tracks_per_cam_h * all_cams * prefilter
edge_mbps = crops_h * crop_kb * 8 / 1000 / 3600
print(f"central={central:.0f} Mbps  edge={edge_mbps:.3f} Mbps  ratio={central/edge_mbps:,.0f}x")

print("\n== V-E. Negative evidence toy example ==")
prior = {"A": 0.5, "B": 0.3, "C": 0.2}
d_A = 0.6             # ESTIMATE: detection probability of the camera covering A
post = {k_: v * (1 - d_A) if k_ == "A" else v for k_, v in prior.items()}
z = sum(post.values())
print("footage processed, no hit:", {k_: round(v / z, 3) for k_, v in post.items()})
print("footage missing (unknown):", prior)

print("\n== V-F. Retention-aware ordering ==")
# camera: (gain = prob. mass it would detect, latency min, minutes until overwrite)
cams_ = {"X": (0.10, 20, 360), "Y": (0.06, 30, 40)}
for order in (("X", "Y"), ("Y", "X")):
    t, got = 0, 0.0
    for c in order:
        g, lat, exp = cams_[c]
        t += lat
        if t <= exp:
            got += g
    print(f"order {order}: expected detectable mass kept = {got:.2f}")
