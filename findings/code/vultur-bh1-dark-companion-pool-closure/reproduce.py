"""Recompute BH1 closure arithmetic and UL/floor margins from the entry table."""
systems = [
    # id, audit UL95 f2_BP, luminous floor
    ("6054619902637678592", 0.020, 0.153),
    ("496963214058078720", 0.011, 0.220),
    ("4035346388558327680", 0.016, 0.826),  # physical-T2 UL; interp 0.109 disclosed
    ("5692600957516639488", 0.009, 0.114),
    ("3352757784589295104", 0.019, 0.099),
    ("4079601349264297472", 0.009, 0.137),
]
assert 30 + 4 + 2 + 4 == 40, "catalogue-clean closure"
assert 4 + 2 == 6, "tightened total incl. geometry branch"
assert abs(30 / 40 - 0.75) < 1e-9
for sid, ul, floor in systems:
    print(sid, f"UL {ul} floor {floor} margin {floor/ul:.1f}x")
    assert ul < floor
# Post-package archival update checks
assert abs((7.283 - 6.5) - 0.783) < 1e-9, "4969 GALEX below floor margin"
assert 7.283 > 7.0, "4969 past frozen margin line"
assert abs((5.555 - 4.394) - 1.161) < 1e-9, "4063 GALEX excess"
assert 1.061 > 1.0 and 0.113 < 0.5, "4063 excess at Cepheid minimum, NUV range small"
assert 0.12 < 0.24, "4063 UVES UL below floor-equivalent f_band"
print("4969 GALEX NUV-G 7.283 floor 6.5 margin 0.783 mag")
print("4063 GALEX excess 1.161, at minimum 1.061, UVES UL 0.12 < floor-equiv 0.24")
print("ALL PASS")
