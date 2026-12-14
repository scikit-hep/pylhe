"""
One test per `skhep_testdata` LHE test file, checking that the reader reports the
correct values (not just correct types) for:
  - the <init> line (LHEInitInfo)
  - the first process line (LHEProcInfo), when present
  - the first event's event info (LHEEventInfo)
  - the first event's first particle (LHEParticle)

Expected values were read directly off the raw LHE file content for each case.
"""

import pytest
import skhep_testdata

import pylhe


def _assert_initinfo(initinfo, expected):
    for field_name, expected_value in expected.items():
        value = getattr(initinfo, field_name)
        if isinstance(expected_value, int):
            assert value == expected_value, field_name
        else:
            assert value == pytest.approx(expected_value), field_name


def _assert_procinfo(procinfo, expected):
    for field_name, expected_value in expected.items():
        value = getattr(procinfo, field_name)
        if isinstance(expected_value, int):
            assert value == expected_value, field_name
        else:
            assert value == pytest.approx(expected_value), field_name


def _assert_eventinfo(eventinfo, expected):
    for field_name, expected_value in expected.items():
        value = getattr(eventinfo, field_name)
        if isinstance(expected_value, int):
            assert value == expected_value, field_name
        else:
            assert value == pytest.approx(expected_value), field_name


def _assert_particle(particle, expected):
    for field_name, expected_value in expected.items():
        value = getattr(particle, field_name)
        if isinstance(expected_value, int):
            assert value == expected_value, field_name
        else:
            assert value == pytest.approx(expected_value), field_name


def test_values_madgraph_2_0_0_wbj():
    file = skhep_testdata.data_path("pylhe-testfile-madgraph-2.0.0-wbj.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": 21100,
            "PDFsetB": 21100,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 50.109086,
            "error": 0.089185414,
            "unitWeight": 50.109093,
            "procId": 66,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 5,
            "pid": 66,
            "weight": 50.109093,
            "scale": 141.37688,
            "aqed": 0.0075563862,
            "aqcd": 0.12114027,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 5,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 143.22906,
            "e": 143.30946,
            "m": 4.8,
            "lifetime": 0.0,
            "spin": 0.0,
        },
    )


def test_values_madgraph_2_2_1_Z_ckkwl():
    file = skhep_testdata.data_path("pylhe-testfile-madgraph-2.2.1-Z-ckkwl.lhe.gz")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 3500.0,
            "energyB": 3500.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 10800,
            "PDFsetB": 10800,
            "weightingStrategy": 3,
            "numProcesses": 3,
        },
    )
    assert len(lhefile.init.procInfo) == 3
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 336.4978325,
            "error": 0.57833069206,
            "unitWeight": 0.32443,
            "procId": 3,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 7,
            "pid": 3,
            "weight": 0.32443,
            "scale": 91.188,
            "aqed": 0.007546771,
            "aqcd": 0.1179815,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": -2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 0,
            "color2": 501,
            "px": 0.0,
            "py": 0.0,
            "pz": 108.51718273,
            "e": 108.51718273,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 1.0,
        },
    )


def test_values_madgraph_2_2_1_Z_fxfx():
    file = skhep_testdata.data_path("pylhe-testfile-madgraph-2.2.1-Z-fxfx.lhe.gz")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 3500.0,
            "energyB": 3500.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": 10800,
            "PDFsetB": 10800,
            "weightingStrategy": -4,
            "numProcesses": 2,
        },
    )
    assert len(lhefile.init.procInfo) == 2
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 1103.1729,
            "error": 8.8897152,
            "unitWeight": 5394.4305,
            "procId": 2,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 6,
            "pid": 2,
            "weight": -5394.4305,
            "scale": 17.042042,
            "aqed": 0.0075467716,
            "aqcd": 0.118,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 21,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 502,
            "px": 0.0,
            "py": 0.0,
            "pz": 3.5118509,
            "e": 3.5118509,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_madgraph_2_2_1_Z_mlm():
    file = skhep_testdata.data_path("pylhe-testfile-madgraph-2.2.1-Z-mlm.lhe.gz")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 3500.0,
            "energyB": 3500.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 10800,
            "PDFsetB": 10800,
            "weightingStrategy": 3,
            "numProcesses": 3,
        },
    )
    assert len(lhefile.init.procInfo) == 3
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 607.33273992,
            "error": 1.4435748608,
            "unitWeight": 0.37513,
            "procId": 3,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 5,
            "pid": 1,
            "weight": 0.37513,
            "scale": 91.188,
            "aqed": 0.007546771,
            "aqcd": 0.1179815,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 58.437780464,
            "e": 58.437780464,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": -1.0,
        },
    )


def test_values_madgraph5_3_5_8_pp_to_jj():
    file = skhep_testdata.data_path("pylhe-testfile-madgraph5-3.5.8-pp_to_jj.lhe.gz")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 6500.0,
            "energyB": 6500.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 247000,
            "PDFsetB": 247000,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 699670700.0,
            "error": 4219275.0,
            "unitWeight": 699670700.0,
            "procId": 1,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 4,
            "pid": 1,
            "weight": 699670670.0,
            "scale": 24.38747,
            "aqed": 0.007546771,
            "aqcd": 0.1669959,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 21,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 503,
            "color2": 501,
            "px": 0.0,
            "py": 0.0,
            "pz": 67.766956178,
            "e": 67.766956178,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 1.0,
        },
    )


def test_values_powheg_box_v2_directphoton():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-directphoton.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 6500.0,
            "energyB": 6500.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": -1.0, "error": -1.0, "unitWeight": 1.0, "procId": 10001},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 5,
            "pid": 10001,
            "weight": 2.00918,
            "scale": 1285.35,
            "aqed": 0.00729735,
            "aqcd": 0.0884483,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 512,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 3037.697121,
            "e": 3037.697121,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_powheg_box_v2_hvq():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-hvq.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 2510.0,
            "energyB": 2510.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 7217.2, "error": 887.364, "unitWeight": 1.0, "procId": 10001},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 7,
            "pid": 10001,
            "weight": 11145300.0,
            "scale": 2.42132,
            "aqed": -1.0,
            "aqcd": 0.32183,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": -2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 0,
            "color2": 502,
            "px": 0.0,
            "py": 0.0,
            "pz": 0.1596673772,
            "e": 0.1596673772,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_powheg_box_v2_trijet():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-trijet.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": -1.0, "error": -1.0, "unitWeight": 1.0, "procId": 10001},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 6,
            "pid": 10001,
            "weight": 33730800.0,
            "scale": 20.6906,
            "aqed": -1.0,
            "aqcd": 0.165159,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 502,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 461.5388147,
            "e": 461.5388147,
            "m": 1.811777444e-07,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_powheg_box_v2_W():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-W.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 4958.79, "error": 3.32876, "unitWeight": 1.0, "procId": 10011},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 6,
            "pid": 10011,
            "weight": 5011.86,
            "scale": 9.38453,
            "aqed": -1.0,
            "aqcd": 0.198941,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 3,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 45.46110922,
            "e": 45.46110922,
            "m": 1.012081904e-07,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_powheg_box_v2_Zj():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-Zj.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": -2212,
            "energyA": 980.0,
            "energyB": 980.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 141.939, "error": 21.6282, "unitWeight": 1.0, "procId": 10001},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 7,
            "pid": 10001,
            "weight": 141.997,
            "scale": 4.40024,
            "aqed": -1.0,
            "aqcd": 0.254071,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 42.30413288,
            "e": 42.30413288,
            "m": 1.497938923e-07,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_powheg_box_v2_Z():
    file = skhep_testdata.data_path("pylhe-testfile-powheg-box-v2-Z.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 1205.36, "error": 1.73235, "unitWeight": 1.0, "procId": 10011},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 6,
            "pid": 10011,
            "weight": 1223.55,
            "scale": 15.4156,
            "aqed": -1.0,
            "aqcd": 0.181256,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 511,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 401.878372,
            "e": 401.878372,
            "m": 2.989934778e-06,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_pr180():
    file = skhep_testdata.data_path("pylhe-testfile-pr180.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 6500.0,
            "energyB": 6500.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 247000,
            "PDFsetB": 247000,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 2.894732e-19,
            "error": 9.713655e-22,
            "unitWeight": 2.894732e-19,
            "procId": 1,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 9,
            "pid": 1,
            "weight": 2.8947316e-19,
            "scale": 29.26979,
            "aqed": 0.007818608,
            "aqcd": 0.1606303,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 502,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 1702.8511987,
            "e": 1702.8511987,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": -1.0,
        },
    )


def test_values_pr29():
    file = skhep_testdata.data_path("pylhe-testfile-pr29.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 1,
            "beamB": 2,
            "energyA": 1.234567,
            "energyB": 2.345678,
            "PDFgroupA": 3,
            "PDFgroupB": 4,
            "PDFsetA": 5,
            "PDFsetB": 6,
            "weightingStrategy": 7,
            "numProcesses": 8,
        },
    )
    # The v1 test file has no process lines.
    assert lhefile.init.procInfo == []
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 9,
            "pid": 0,
            "weight": 0.0750624,
            "scale": 0.0,
            "aqed": 0.0,
            "aqcd": 0.0,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 211,
            "status": 0,
            "mother1": 0,
            "mother2": 0,
            "color1": 0,
            "color2": 0,
            "px": -0.31463804033,
            "py": -0.63041724109,
            "pz": 8.5343193374,
            "e": 8.5644657479,
            "m": 0.138,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_pythia_6_413_ttbar():
    file = skhep_testdata.data_path("pylhe-testfile-pythia-6.413-ttbar.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": -2212,
            "energyA": 980.0,
            "energyB": 980.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 7,
            "PDFsetB": 7,
            "weightingStrategy": 3,
            "numProcesses": 2,
        },
    )
    assert len(lhefile.init.procInfo) == 2
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 5.220106, "error": 0.5384128, "unitWeight": 1.0, "procId": 81},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 12,
            "pid": 81,
            "weight": 1.0,
            "scale": 173.3125,
            "aqed": 0.007819848,
            "aqcd": 0.1156692,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 2,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 101,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 108.38163607,
            "e": 108.38163607,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_pythia_8_3_14_weakbosons():
    file = skhep_testdata.data_path("pylhe-testfile-pythia-8.3.14-weakbosons.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": 0,
            "PDFsetB": 0,
            "weightingStrategy": 3,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 48.76776, "error": 2.195044, "unitWeight": 1.0, "procId": 9999},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 8,
            "pid": 9999,
            "weight": 1.0,
            "scale": 88.33059,
            "aqed": 0.00781469,
            "aqcd": 0.1306598,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 4,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 101,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 50.881346311,
            "e": 50.881346311,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_sherpa_3_0_1_eejjj():
    file = skhep_testdata.data_path("pylhe-testfile-sherpa-3.0.1-eejjj.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 11,
            "beamB": -11,
            "energyA": 22.0,
            "energyB": 22.0,
            "PDFgroupA": 0,
            "PDFgroupB": 0,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": 3,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {"xSection": 1.0, "error": 1.0, "unitWeight": 1.0, "procId": 1},
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 4,
            "pid": 1,
            "weight": 675.65396236,
            "scale": 44.0,
            "aqed": -1.0,
            "aqcd": 0.13366244227,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 11,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 0,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 22.0,
            "e": 22.0,
            "m": 0.0,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_whizard_3_1_4_eeWW():
    file = skhep_testdata.data_path("pylhe-testfile-whizard-3.1.4-eeWW.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": -11,
            "beamB": 11,
            "energyA": 250.0,
            "energyB": 250.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": -1,
            "PDFsetB": -1,
            "weightingStrategy": 3,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 7.1988749153,
            "error": 0.0025187211053,
            "unitWeight": 1.0,
            "procId": 1,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 4,
            "pid": 1,
            "weight": 1.0,
            "scale": 500.0,
            "aqed": -1.0,
            "aqcd": 0.1178,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": -11,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 0,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 250.0,
            "e": 250.0,
            "m": 0.000510997,
            "lifetime": 0.0,
            "spin": 9.0,
        },
    )


def test_values_lhef3():
    file = skhep_testdata.data_path("pylhe-testlhef3.lhe")
    lhefile = pylhe.LHEFile.fromfile(file)
    first_event = next(iter(lhefile.events))

    _assert_initinfo(
        lhefile.init.initInfo,
        {
            "beamA": 2212,
            "beamB": 2212,
            "energyA": 4000.0,
            "energyB": 4000.0,
            "PDFgroupA": -1,
            "PDFgroupB": -1,
            "PDFsetA": 21100,
            "PDFsetB": 21100,
            "weightingStrategy": -4,
            "numProcesses": 1,
        },
    )
    assert len(lhefile.init.procInfo) == 1
    _assert_procinfo(
        lhefile.init.procInfo[0],
        {
            "xSection": 50.109086,
            "error": 0.089185414,
            "unitWeight": 50.109093,
            "procId": 66,
        },
    )
    _assert_eventinfo(
        first_event.eventinfo,
        {
            "nparticles": 5,
            "pid": 66,
            "weight": 50.109093,
            "scale": 141.37688,
            "aqed": 0.0075563862,
            "aqcd": 0.12114027,
        },
    )
    _assert_particle(
        first_event.particles[0],
        {
            "id": 5,
            "status": -1,
            "mother1": 0,
            "mother2": 0,
            "color1": 501,
            "color2": 0,
            "px": 0.0,
            "py": 0.0,
            "pz": 143.22906,
            "e": 143.30946,
            "m": 4.8,
            "lifetime": 0.0,
            "spin": 0.0,
        },
    )
