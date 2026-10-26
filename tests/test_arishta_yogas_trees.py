"""Arishta yogas: decision-tree branch tests (constructed charts, frozen).
Run from repo root."""

import os
import sys

sys.path.insert(0, os.getcwd())
from astrology.yogas.engine import YogaVerifier


def run(name, p, asc, options=None, **kw):
    v = YogaVerifier(options=options)
    v.yogas = [{"name": name}]
    kw.setdefault("yoga_options", {"allow_unsourced_rules": True})  # DB-rule tests
    r = v.verify_chart(p, asc, **kw)
    return (r[0].get("strength_analysis", True)) if r else None


def test_daridra_bphs_42_2_alone():
    p = {
        "Sun": 26.5,
        "Mercury": 52.84,
        "Venus": 68.73,
        "Moon": 262.65,
        "Mars": 318.85,
        "Jupiter": 98.45,
        "Saturn": 121.45,
        "Rahu": 296.75,
        "Ketu": 116.75,
    }
    r = run("daridra yoga", p, 89.35, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.2"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_3_alone():
    p = {
        "Sun": 220.5,
        "Mercury": 226.9,
        "Venus": 253.42,
        "Moon": 32.55,
        "Mars": 89.35,
        "Jupiter": 10.55,
        "Saturn": 311.15,
        "Rahu": 140.15,
        "Ketu": 320.15,
    }
    r = run("daridra yoga", p, 71.95, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.3"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_4_alone():
    p = {
        "Sun": 23.5,
        "Mercury": 33.45,
        "Venus": 54.67,
        "Moon": 330.15,
        "Mars": 19.95,
        "Jupiter": 190.05,
        "Saturn": 152.25,
        "Rahu": 161.15,
        "Ketu": 341.15,
    }
    r = run("daridra yoga", p, 343.15000000000003, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.4"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_5_alone():
    p = {
        "Sun": 333.5,
        "Mercury": 309.79,
        "Venus": 337.62,
        "Moon": 100.55,
        "Mars": 36.95,
        "Jupiter": 311.75,
        "Saturn": 82.45,
        "Rahu": 265.95,
        "Ketu": 85.95,
    }
    r = run("daridra yoga", p, 294.75, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.5"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_6_alone():
    p = {
        "Sun": 32.5,
        "Mercury": 36.58,
        "Venus": 5.75,
        "Moon": 34.85,
        "Mars": 357.25,
        "Jupiter": 25.05,
        "Saturn": 12.35,
        "Rahu": 58.85,
        "Ketu": 238.85,
    }
    r = run("daridra yoga", p, 291.45, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.6"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_7_alone():
    p = {
        "Sun": 265.5,
        "Mercury": 291.0,
        "Venus": 277.21,
        "Moon": 182.45,
        "Mars": 349.15,
        "Jupiter": 5.05,
        "Saturn": 266.55,
        "Rahu": 104.55,
        "Ketu": 284.55,
    }
    r = run("daridra yoga", p, 228.35000000000002, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.7"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_8_alone():
    p = {
        "Sun": 187.5,
        "Mercury": 202.47,
        "Venus": 166.15,
        "Moon": 233.35,
        "Mars": 248.45,
        "Jupiter": 303.95,
        "Saturn": 151.35,
        "Rahu": 267.75,
        "Ketu": 87.75,
    }
    r = run("daridra yoga", p, 65.64999999999999, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.8"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_9_alone():
    p = {
        "Sun": 210.5,
        "Mercury": 196.12,
        "Venus": 247.58,
        "Moon": 164.25,
        "Mars": 174.95,
        "Jupiter": 353.55,
        "Saturn": 304.85,
        "Rahu": 2.15,
        "Ketu": 182.15,
    }
    r = run("daridra yoga", p, 283.15000000000003, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.9"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_10_alone():
    p = {
        "Sun": 123.5,
        "Mercury": 126.67,
        "Venus": 89.18,
        "Moon": 212.05,
        "Mars": 138.95,
        "Jupiter": 299.35,
        "Saturn": 332.35,
        "Rahu": 71.55,
        "Ketu": 251.55,
    }
    r = run("daridra yoga", p, 36.65, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.10"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_11_alone():
    p = {
        "Sun": 298.5,
        "Mercury": 295.8,
        "Venus": 293.77,
        "Moon": 166.25,
        "Mars": 200.15,
        "Jupiter": 309.35,
        "Saturn": 56.45,
        "Rahu": 346.05,
        "Ketu": 166.05,
    }
    r = run("daridra yoga", p, 226.65, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.11"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_16_alone():
    p = {
        "Sun": 120.5,
        "Mercury": 98.42,
        "Venus": 152.76,
        "Moon": 287.75,
        "Mars": 72.05,
        "Jupiter": 336.65,
        "Saturn": 76.15,
        "Rahu": 302.85,
        "Ketu": 122.85,
    }
    r = run("daridra yoga", p, 37.849999999999994, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.16"]}.items():
        assert r[k] == v, k


def test_daridra_bphs_42_17_alone():
    p = {
        "Sun": 23.5,
        "Mercury": 13.78,
        "Venus": 57.4,
        "Moon": 113.45,
        "Mars": 336.65,
        "Jupiter": 100.35,
        "Saturn": 326.85,
        "Rahu": 10.85,
        "Ketu": 190.85,
    }
    r = run("daridra yoga", p, 354.85, options=None, **{})
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.17"]}.items():
        assert r[k] == v, k


def test_daridra_42_5_enemy_sign_option():
    p = {
        "Sun": 234.5,
        "Mercury": 232.7,
        "Venus": 252.66,
        "Moon": 36.25,
        "Mars": 295.45,
        "Jupiter": 144.35,
        "Saturn": 245.95,
        "Rahu": 345.05,
        "Ketu": 165.05,
    }
    r = run(
        "daridra yoga",
        p,
        39.349999999999994,
        options={"daridra_42_5_ripu": "enemy_sign"},
        **{},
    )
    assert r is not None
    for k, v in {"bphs_42_clauses": ["42.5"]}.items():
        assert r[k] == v, k


def test_pd657_h2_lord_dusthana_only():
    p = {
        "Sun": 127.5,
        "Mercury": 118.53,
        "Venus": 135.35,
        "Moon": 42.35,
        "Mars": 304.65,
        "Jupiter": 118.65,
        "Saturn": 32.55,
        "Rahu": 42.95,
        "Ketu": 222.95,
    }
    r = run("nīhśva (nissva) yoga", p, 154.95000000000002, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h2_malefic_join_only():
    p = {
        "Sun": 17.5,
        "Mercury": 1.32,
        "Venus": 348.72,
        "Moon": 356.95,
        "Mars": 322.25,
        "Jupiter": 211.65,
        "Saturn": 59.85,
        "Rahu": 158.75,
        "Ketu": 338.75,
    }
    r = run("nīhśva (nissva) yoga", p, 302.65000000000003, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Ketu"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h2_malefic_aspect_only():
    p = {
        "Sun": 330.5,
        "Mercury": 328.47,
        "Venus": 322.02,
        "Moon": 353.55,
        "Mars": 114.25,
        "Jupiter": 166.15,
        "Saturn": 125.55,
        "Rahu": 131.45,
        "Ketu": 311.45,
    }
    r = run("nīhśva (nissva) yoga", p, 11.55, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Saturn"],
    }.items():
        assert r[k] == v, k


def test_pd657_h2_none():
    p = {
        "Sun": 80.5,
        "Mercury": 77.25,
        "Venus": 82.66,
        "Moon": 98.35,
        "Mars": 277.15,
        "Jupiter": 255.85,
        "Saturn": 283.05,
        "Rahu": 157.45,
        "Ketu": 337.45,
    }
    r = run("nīhśva (nissva) yoga", p, 16.55, options=None, **{})
    assert r is None


def test_pd657_h3_lord_dusthana_only():
    p = {
        "Sun": 309.5,
        "Mercury": 300.27,
        "Venus": 269.38,
        "Moon": 158.95,
        "Mars": 1.45,
        "Jupiter": 92.85,
        "Saturn": 129.65,
        "Rahu": 47.35,
        "Ketu": 227.35,
    }
    r = run("mrityu (mṛti) yoga", p, 98.75, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h3_malefic_join_only():
    p = {
        "Sun": 92.5,
        "Mercury": 111.99,
        "Venus": 90.57,
        "Moon": 207.65,
        "Mars": 276.75,
        "Jupiter": 185.55,
        "Saturn": 351.45,
        "Rahu": 199.05,
        "Ketu": 19.05,
    }
    r = run("mrityu (mṛti) yoga", p, 296.45, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Saturn"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h3_malefic_aspect_only():
    p = {
        "Sun": 341.5,
        "Mercury": 331.06,
        "Venus": 330.32,
        "Moon": 84.55,
        "Mars": 144.15,
        "Jupiter": 48.95,
        "Saturn": 4.85,
        "Rahu": 321.35,
        "Ketu": 141.35,
    }
    r = run("mrityu (mṛti) yoga", p, 98.45, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Sun"],
    }.items():
        assert r[k] == v, k


def test_pd657_h3_none():
    p = {
        "Sun": 21.5,
        "Mercury": 356.38,
        "Venus": 45.96,
        "Moon": 128.55,
        "Mars": 52.15,
        "Jupiter": 144.45,
        "Saturn": 205.45,
        "Rahu": 323.85,
        "Ketu": 143.85,
    }
    r = run("mrityu (mṛti) yoga", p, 108.75, options=None, **{})
    assert r is None


def test_pd657_h4_lord_dusthana_only():
    p = {
        "Sun": 304.5,
        "Mercury": 279.0,
        "Venus": 271.03,
        "Moon": 147.75,
        "Mars": 134.85,
        "Jupiter": 30.75,
        "Saturn": 328.15,
        "Rahu": 314.35,
        "Ketu": 134.35,
    }
    r = run("kuhu yoga", p, 321.55, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h4_malefic_join_only():
    p = {
        "Sun": 131.5,
        "Mercury": 153.52,
        "Venus": 172.03,
        "Moon": 201.75,
        "Mars": 222.75,
        "Jupiter": 238.55,
        "Saturn": 11.65,
        "Rahu": 135.55,
        "Ketu": 315.55,
    }
    r = run("kuhu yoga", p, 282.85, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Saturn"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h4_malefic_aspect_only():
    p = {
        "Sun": 178.5,
        "Mercury": 204.07,
        "Venus": 145.64,
        "Moon": 238.15,
        "Mars": 322.75,
        "Jupiter": 22.75,
        "Saturn": 26.15,
        "Rahu": 271.15,
        "Ketu": 91.15,
    }
    r = run("kuhu yoga", p, 249.85000000000002, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Sun"],
    }.items():
        assert r[k] == v, k


def test_pd657_h4_none():
    p = {
        "Sun": 89.5,
        "Mercury": 100.21,
        "Venus": 66.31,
        "Moon": 73.55,
        "Mars": 251.95,
        "Jupiter": 162.95,
        "Saturn": 94.25,
        "Rahu": 79.75,
        "Ketu": 259.75,
    }
    r = run("kuhu yoga", p, 59.55, options=None, **{})
    assert r is None


def test_pd657_h5_lord_dusthana_only():
    p = {
        "Sun": 152.5,
        "Mercury": 152.43,
        "Venus": 178.89,
        "Moon": 33.35,
        "Mars": 105.25,
        "Jupiter": 254.45,
        "Saturn": 282.35,
        "Rahu": 331.55,
        "Ketu": 151.55,
    }
    r = run("pamara yoga", p, 10.55, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h5_malefic_join_only():
    p = {
        "Sun": 240.5,
        "Mercury": 260.4,
        "Venus": 227.23,
        "Moon": 83.85,
        "Mars": 21.15,
        "Jupiter": 312.05,
        "Saturn": 274.45,
        "Rahu": 345.55,
        "Ketu": 165.55,
    }
    r = run("pamara yoga", p, 257.45, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Mars"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h5_malefic_aspect_only():
    p = {
        "Sun": 49.5,
        "Mercury": 68.85,
        "Venus": 4.84,
        "Moon": 42.35,
        "Mars": 117.85,
        "Jupiter": 190.35,
        "Saturn": 12.95,
        "Rahu": 113.95,
        "Ketu": 293.95,
    }
    r = run("pamara yoga", p, 310.65000000000003, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Saturn"],
    }.items():
        assert r[k] == v, k


def test_pd657_h5_none():
    p = {
        "Sun": 304.5,
        "Mercury": 306.73,
        "Venus": 287.67,
        "Moon": 207.25,
        "Mars": 277.35,
        "Jupiter": 55.05,
        "Saturn": 36.15,
        "Rahu": 104.15,
        "Ketu": 284.15,
    }
    r = run("pamara yoga", p, 57.65, options=None, **{})
    assert r is None


def test_pd657_h7_lord_dusthana_only():
    p = {
        "Sun": 162.5,
        "Mercury": 152.86,
        "Venus": 193.78,
        "Moon": 107.85,
        "Mars": 260.25,
        "Jupiter": 343.75,
        "Saturn": 85.65,
        "Rahu": 317.15,
        "Ketu": 137.15,
    }
    r = run("duskrti yoga", p, 238.35000000000002, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h7_malefic_join_only():
    p = {
        "Sun": 242.5,
        "Mercury": 217.19,
        "Venus": 285.59,
        "Moon": 53.05,
        "Mars": 90.65,
        "Jupiter": 359.85,
        "Saturn": 55.45,
        "Rahu": 30.65,
        "Ketu": 210.65,
    }
    r = run("duskrti yoga", p, 214.05, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Saturn", "Rahu"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h7_malefic_aspect_only():
    p = {
        "Sun": 54.5,
        "Mercury": 73.2,
        "Venus": 51.96,
        "Moon": 284.05,
        "Mars": 53.35,
        "Jupiter": 151.95,
        "Saturn": 47.65,
        "Rahu": 272.15,
        "Ketu": 92.15,
    }
    r = run("duskrti yoga", p, 34.349999999999994, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Sun", "Mars", "Saturn"],
    }.items():
        assert r[k] == v, k


def test_pd657_h7_none():
    p = {
        "Sun": 158.5,
        "Mercury": 143.63,
        "Venus": 192.84,
        "Moon": 42.85,
        "Mars": 301.75,
        "Jupiter": 160.25,
        "Saturn": 260.95,
        "Rahu": 265.95,
        "Ketu": 85.95,
    }
    r = run("duskrti yoga", p, 203.75, options=None, **{})
    assert r is None


def test_pd657_h9_lord_dusthana_only():
    p = {
        "Sun": 263.5,
        "Mercury": 262.45,
        "Venus": 234.7,
        "Moon": 82.45,
        "Mars": 347.25,
        "Jupiter": 326.75,
        "Saturn": 343.05,
        "Rahu": 227.25,
        "Ketu": 47.25,
    }
    r = run("nirbhagya yoga", p, 232.25, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h9_malefic_join_only():
    p = {
        "Sun": 0.5,
        "Mercury": 12.43,
        "Venus": 335.96,
        "Moon": 231.65,
        "Mars": 25.85,
        "Jupiter": 235.25,
        "Saturn": 41.35,
        "Rahu": 70.65,
        "Ketu": 250.65,
    }
    r = run("nirbhagya yoga", p, 171.35000000000002, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Saturn"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h9_malefic_aspect_only():
    p = {
        "Sun": 316.5,
        "Mercury": 328.97,
        "Venus": 349.33,
        "Moon": 263.35,
        "Mars": 342.15,
        "Jupiter": 48.55,
        "Saturn": 87.95,
        "Rahu": 143.95,
        "Ketu": 323.95,
    }
    r = run("nirbhagya yoga", p, 307.35, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Mars"],
    }.items():
        assert r[k] == v, k


def test_pd657_h9_none():
    p = {
        "Sun": 297.5,
        "Mercury": 293.09,
        "Venus": 316.27,
        "Moon": 73.95,
        "Mars": 247.75,
        "Jupiter": 356.85,
        "Saturn": 66.95,
        "Rahu": 227.05,
        "Ketu": 47.05,
    }
    r = run("nirbhagya yoga", p, 133.05, options=None, **{})
    assert r is None


def test_pd657_h10_lord_dusthana_only():
    p = {
        "Sun": 0.5,
        "Mercury": 14.59,
        "Venus": 28.41,
        "Moon": 352.45,
        "Mars": 180.95,
        "Jupiter": 28.75,
        "Saturn": 183.95,
        "Rahu": 46.85,
        "Ketu": 226.85,
    }
    r = run("dur yoga", p, 45.25, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h10_malefic_join_only():
    p = {
        "Sun": 44.5,
        "Mercury": 57.26,
        "Venus": 47.49,
        "Moon": 41.85,
        "Mars": 168.95,
        "Jupiter": 256.35,
        "Saturn": 242.25,
        "Rahu": 124.15,
        "Ketu": 304.15,
    }
    r = run("dur yoga", p, 219.15, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Rahu"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h10_malefic_aspect_only():
    p = {
        "Sun": 279.5,
        "Mercury": 284.54,
        "Venus": 250.72,
        "Moon": 252.65,
        "Mars": 313.05,
        "Jupiter": 179.25,
        "Saturn": 224.25,
        "Rahu": 61.15,
        "Ketu": 241.15,
    }
    r = run("dur yoga", p, 238.65, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Mars", "Saturn"],
    }.items():
        assert r[k] == v, k


def test_pd657_h10_none():
    p = {
        "Sun": 131.5,
        "Mercury": 144.75,
        "Venus": 143.27,
        "Moon": 306.95,
        "Mars": 224.35,
        "Jupiter": 354.95,
        "Saturn": 220.95,
        "Rahu": 25.35,
        "Ketu": 205.35,
    }
    r = run("dur yoga", p, 72.45, options=None, **{})
    assert r is None


def test_pd657_h11_lord_dusthana_only():
    p = {
        "Sun": 177.5,
        "Mercury": 179.11,
        "Venus": 166.59,
        "Moon": 97.45,
        "Mars": 164.05,
        "Jupiter": 74.15,
        "Saturn": 10.85,
        "Rahu": 259.85,
        "Ketu": 79.85,
    }
    r = run("daridra yoga (phaladeepika)", p, 208.65, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": True,
        "malefics_joining": [],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h11_malefic_join_only():
    p = {
        "Sun": 245.5,
        "Mercury": 240.76,
        "Venus": 281.62,
        "Moon": 130.35,
        "Mars": 342.55,
        "Jupiter": 54.95,
        "Saturn": 319.45,
        "Rahu": 210.75,
        "Ketu": 30.75,
    }
    r = run("daridra yoga (phaladeepika)", p, 307.65000000000003, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": ["Sun"],
        "malefics_aspecting": [],
    }.items():
        assert r[k] == v, k


def test_pd657_h11_malefic_aspect_only():
    p = {
        "Sun": 185.5,
        "Mercury": 202.83,
        "Venus": 163.28,
        "Moon": 252.95,
        "Mars": 301.95,
        "Jupiter": 307.65,
        "Saturn": 227.95,
        "Rahu": 191.05,
        "Ketu": 11.05,
    }
    r = run("daridra yoga (phaladeepika)", p, 186.25, options=None, **{})
    assert r is not None
    for k, v in {
        "lord_in_dusthana": False,
        "malefics_joining": [],
        "malefics_aspecting": ["Mars", "Saturn"],
    }.items():
        assert r[k] == v, k


def test_pd657_h11_none():
    p = {
        "Sun": 85.5,
        "Mercury": 63.35,
        "Venus": 55.14,
        "Moon": 323.25,
        "Mars": 245.45,
        "Jupiter": 54.95,
        "Saturn": 61.05,
        "Rahu": 54.45,
        "Ketu": 234.45,
    }
    r = run("daridra yoga (phaladeepika)", p, 86.85, options=None, **{})
    assert r is None


def test_jaimini_ayu_majority_long():
    p = {
        "Sun": 106.5,
        "Mercury": 107.37,
        "Venus": 129.71,
        "Moon": 44.75,
        "Mars": 65.45,
        "Jupiter": 83.25,
        "Saturn": 340.35,
        "Rahu": 238.25,
        "Ketu": 58.25,
    }
    r = run(
        "jaimini ayu yoga",
        p,
        348.55,
        options=None,
        **{"special_lagnas": {"Hora Lagna": 194.65}},
    )
    assert r is not None
    for k, v in {
        "pairs": {"L1-L8": "Long", "Saturn-Moon": "Long", "Lagna-HL": "Short"},
        "base_category": "Long",
        "category": "Long",
    }.items():
        assert r[k] == v, k


def test_jaimini_ayu_all_differ_uses_lagna_hl():
    p = {
        "Sun": 211.5,
        "Mercury": 226.46,
        "Venus": 179.68,
        "Moon": 194.45,
        "Mars": 18.95,
        "Jupiter": 327.45,
        "Saturn": 353.75,
        "Rahu": 65.95,
        "Ketu": 245.95,
    }
    r = run(
        "jaimini ayu yoga",
        p,
        246.75,
        options=None,
        **{"special_lagnas": {"Hora Lagna": 225.25}},
    )
    assert r is not None
    for k, v in {
        "pairs": {"L1-L8": "Medium", "Saturn-Moon": "Short", "Lagna-HL": "Long"},
        "base_category": "Long",
        "category": "Long",
    }.items():
        assert r[k] == v, k


def test_jaimini_ayu_moon_1_7_overrides():
    p = {
        "Sun": 113.5,
        "Mercury": 99.91,
        "Venus": 114.12,
        "Moon": 146.15,
        "Mars": 197.05,
        "Jupiter": 275.25,
        "Saturn": 261.45,
        "Rahu": 78.15,
        "Ketu": 258.15,
    }
    r = run(
        "jaimini ayu yoga",
        p,
        328.35,
        options=None,
        **{"special_lagnas": {"Hora Lagna": 45.05}},
    )
    assert r is not None
    for k, v in {
        "pairs": {"L1-L8": "Short", "Saturn-Moon": "Long", "Lagna-HL": "Short"},
        "base_category": "Long",
        "category": "Long",
    }.items():
        assert r[k] == v, k


def test_jaimini_ayu_kakshya_increase_medium_to_long():
    p = {
        "Sun": 22.5,
        "Mercury": 14.86,
        "Venus": 10.12,
        "Moon": 204.35,
        "Mars": 9.25,
        "Jupiter": 304.95,
        "Saturn": 226.85,
        "Rahu": 110.75,
        "Ketu": 290.75,
    }
    r = run(
        "jaimini ayu yoga",
        p,
        145.35000000000002,
        options=None,
        **{"special_lagnas": {"Hora Lagna": 178.45000000000002}},
    )
    assert r is not None
    for k, v in {
        "pairs": {"L1-L8": "Medium", "Saturn-Moon": "Medium", "Lagna-HL": "Long"},
        "base_category": "Medium",
        "category": "Long",
    }.items():
        assert r[k] == v, k


def test_jaimini_ayu_kakshya_decrease_blocks_long():
    p = {
        "Sun": 82.5,
        "Mercury": 61.74,
        "Venus": 97.47,
        "Moon": 193.25,
        "Mars": 30.85,
        "Jupiter": 305.75,
        "Saturn": 110.85,
        "Rahu": 151.85,
        "Ketu": 331.85,
    }
    r = run(
        "jaimini ayu yoga",
        p,
        214.35000000000002,
        options=None,
        **{"special_lagnas": {"Hora Lagna": 308.15000000000003}},
    )
    assert r is None


def test_arishta_bhanga_10_5_alone():
    p = {
        "Sun": 1.5,
        "Mercury": 17.49,
        "Venus": 331.12,
        "Moon": 236.75,
        "Mars": 153.85,
        "Jupiter": 248.95,
        "Saturn": 133.25,
        "Rahu": 96.55,
        "Ketu": 276.55,
    }
    r = run("arishta bhanga (kendra-shubha)", p, 134.75, options=None, **{})
    assert r is not None
    for k, v in {"branches": ["BPHS 10.5"]}.items():
        assert r[k] == v, k


def test_shashta_jp_4_44():
    p = {
        "Sun": 186.5,
        "Mercury": 202.06,
        "Venus": 222.45,
        "Moon": 158.35,
        "Mars": 157.15,
        "Jupiter": 329.15,
        "Saturn": 332.25,
        "Rahu": 283.35,
        "Ketu": 103.35,
    }
    r = run(
        "shashta-varsha mrityu yoga",
        p,
        319.95,
        options={"shashta_mode": "jp_4_44"},
        **{},
    )
    assert r is not None
    for k, v in {"branches": ["JP 4.44"]}.items():
        assert r[k] == v, k


def test_kaalsarp_rahu_to_ketu():
    p = {
        "Sun": 25.5,
        "Mercury": 22.17,
        "Venus": 14.43,
        "Moon": 324.35,
        "Mars": 39.05,
        "Jupiter": 9.35,
        "Saturn": 56.95,
        "Rahu": 249.15,
        "Ketu": 69.15,
    }
    r = run("kaal sarp yoga", p, 347.45, options=None, **{})
    assert r is not None
    for k, v in {"type": "Kaal Sarp (Rahu->Ketu)"}.items():
        assert r[k] == v, k


def test_kaalsarp_ketu_to_rahu():
    p = {
        "Sun": 78.5,
        "Mercury": 95.57,
        "Venus": 70.23,
        "Moon": 144.65,
        "Mars": 54.85,
        "Jupiter": 135.65,
        "Saturn": 65.35,
        "Rahu": 164.85,
        "Ketu": 344.85,
    }
    r = run("kaal sarp yoga", p, 130.25, options=None, **{})
    assert r is not None
    for k, v in {"type": "Kaal Amrit (Ketu->Rahu)"}.items():
        assert r[k] == v, k


def test_parajata_bj56_formed():
    p = {
        "Sun": 209.5,
        "Mercury": 200.76,
        "Venus": 168.0,
        "Moon": 126.75,
        "Mars": 235.25,
        "Jupiter": 144.95,
        "Saturn": 195.35,
        "Rahu": 29.35,
        "Ketu": 209.35,
    }
    r = run("parajata yoga", p, 217.45000000000002, options=None, **{})
    assert r is not None
    for k, v in {"reasons": ["Jupiter does not aspect both Lagna and Moon"]}.items():
        assert r[k] == v, k


def test_parajata_bj56_not_formed():
    p = {
        "Sun": 75.5,
        "Mercury": 84.37,
        "Venus": 76.32,
        "Moon": 178.25,
        "Mars": 286.45,
        "Jupiter": 288.45,
        "Saturn": 129.15,
        "Rahu": 172.45,
        "Ketu": 352.45,
    }
    r = run("parajata yoga", p, 177.75, options=None, **{})
    assert r is None


def test_bhadra_vishti_formed():
    p = {
        "Sun": 355.5,
        "Mercury": 355.24,
        "Venus": 32.83,
        "Moon": 253.25,
        "Mars": 125.65,
        "Jupiter": 161.75,
        "Saturn": 34.15,
        "Rahu": 35.65,
        "Ketu": 215.65,
    }
    r = run("bhadra dosha", p, 282.55, options=None, **{})
    assert r is not None


def test_jaimini_daridra_12th_from_al():
    p = {
        "Sun": 118.5,
        "Mercury": 131.22,
        "Venus": 154.4,
        "Moon": 12.95,
        "Mars": 39.55,
        "Jupiter": 126.45,
        "Saturn": 162.15,
        "Rahu": 297.75,
        "Ketu": 117.75,
    }
    r = run("jaimini daridra yoga", p, 85.75, options=None, **{})
    assert r is not None
    for k, v in {"conditions": ["Venus_12th_from_AL"]}.items():
        assert r[k] == v, k


def test_jaimini_daridra_kk_kendra_lord():
    p = {
        "Sun": 127.5,
        "Mercury": 148.07,
        "Venus": 149.73,
        "Moon": 219.25,
        "Mars": 253.55,
        "Jupiter": 270.95,
        "Saturn": 149.25,
        "Rahu": 51.55,
        "Ketu": 231.55,
    }
    r = run("jaimini daridra yoga", p, 66.85, options=None, **{})
    assert r is not None
    for k, v in {
        "conditions": ["kendra_lord_Jupiter_from_KK", "kendra_lord_Jupiter_from_KK"]
    }.items():
        assert r[k] == v, k


def test_homeless_rule60_saturn_ketu_alone():
    p = {
        "Sun": 14.5,
        "Mercury": 15.41,
        "Venus": 21.19,
        "Moon": 287.35,
        "Mars": 126.75,
        "Jupiter": 193.55,
        "Saturn": 357.35,
        "Rahu": 151.45,
        "Ketu": 331.45,
    }
    r = run("suka nadi — housing deprivation, rule 60", p, 263.35, options=None, **{})
    assert r is None


def test_homeless_rule81():
    p = {
        "Sun": 144.5,
        "Mercury": 131.72,
        "Venus": 122.16,
        "Moon": 79.15,
        "Mars": 345.15,
        "Jupiter": 158.05,
        "Saturn": 75.25,
        "Rahu": 341.35,
        "Ketu": 161.35,
    }
    r = run(
        "suka nadi — residence ownership, rule 61",
        p,
        269.15000000000003,
        options=None,
        **{},
    )
    assert r is not None and r["rule"] == 61


def test_suka_housing_rule60_formed():
    p = {
        "Venus": 160,
        "Moon": 165,
        "Saturn": 245,
        "Ketu": 250,
        "Rahu": 70,
        "Sun": 20,
        "Mars": 40,
        "Mercury": 30,
        "Jupiter": 100,
    }
    r = run("suka nadi — housing deprivation, rule 60", p, 10.0, options=None, **{})
    assert r is not None and r["rule"] == 60 and r["fourth_lord"] == "Moon"


def test_suka_raja_rule16_formed():
    p = {
        "Venus": 15,
        "Rahu": 160,
        "Ketu": 340,
        "Sun": 40,
        "Moon": 50,
        "Mars": 80,
        "Mercury": 90,
        "Jupiter": 100,
        "Saturn": 200,
    }
    r = run("suka nadi — raja yoga, rule 16", p, 10.0, options=None, **{})
    assert r is not None and r["node"] == "Rahu" and r["node_house"] == 6


def test_bahistree_formed():
    p = {
        "Sun": 11.5,
        "Mercury": 10.38,
        "Venus": 24.1,
        "Moon": 180.85,
        "Mars": 195.45,
        "Jupiter": 78.85,
        "Saturn": 239.95,
        "Rahu": 3.75,
        "Ketu": 183.75,
    }
    r = run("bahistree yoga", p, 282.65000000000003, options=None, **{})
    assert r is not None


def test_vimsati_formed():
    p = {
        "Sun": 14.5,
        "Mercury": 355.0,
        "Venus": 9.02,
        "Moon": 101.65,
        "Mars": 100.15,
        "Jupiter": 33.65,
        "Saturn": 22.85,
        "Rahu": 187.25,
        "Ketu": 7.25,
    }
    r = run("vimsati-dina mrityu yoga", p, 108.35, options=None, **{})
    assert r is not None


def test_maheshwara_formed():
    p = {
        "Sun": 284.5,
        "Mercury": 308.86,
        "Venus": 263.47,
        "Moon": 37.35,
        "Mars": 144.55,
        "Jupiter": 260.85,
        "Saturn": 219.35,
        "Rahu": 194.55,
        "Ketu": 14.55,
    }
    r = run("maheshwara yoga", p, 18.85, options=None, **{})
    assert r is None  # q27: a Jaimini significator, not a yoga


def test_jaimini_kemadruma_formed():
    p = {
        "Sun": 209.5,
        "Mercury": 189.34,
        "Venus": 190.75,
        "Moon": 277.75,
        "Mars": 28.65,
        "Jupiter": 65.25,
        "Saturn": 260.95,
        "Rahu": 44.65,
        "Ketu": 224.65,
    }
    r = run("jaimini kemadruma yoga", p, 319.15000000000003, options=None, **{})
    assert r is not None


def test_amitayu_negative_random():
    p = {
        "Sun": 351.5,
        "Mercury": 344.02,
        "Venus": 319.21,
        "Moon": 356.45,
        "Mars": 205.75,
        "Jupiter": 290.25,
        "Saturn": 180.15,
        "Rahu": 337.15,
        "Ketu": 157.15,
    }
    r = run("amitayu yoga", p, 273.05, options=None, **{})
    assert r is None
