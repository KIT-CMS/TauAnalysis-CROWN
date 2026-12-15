from __future__ import annotations  # needed for type annotations in > python 3.7

import os
from typing import List, Union

from code_generation.friend_trees import FriendTreeConfiguration

from .constants import RUN2_ERAS
from .producers import fakefactors as ff

# hadronic tau leg index -> suffix of its correction names
LEGS = {"et": {2: ""}, "mt": {2: ""}, "tt": {1: "", 2: "_subleading"}}

# which non-closure variations become shifts: "coarse" (compound), "fine" (per variable) or "both"
NON_CLOSURE = "coarse"

# also write the terms of every process (fake factor, fractions, DR->SR, non-closure)
SPLIT_INFO = False

# use the ONNX models of ML instead of the classic corrections of the terms they list (the channels and eras in ML)
USE_ML = False

# directory (relative to the analysis folder) containing fake_factors_<scope>.json.gz and FF_corrections_<scope>.json.gz
_RUN3_PAYLOADS = {
    "2022preEE": "payloads/fake_factors/sm/2022",
    "2022postEE": "payloads/fake_factors/sm/2022",
    "2023preBPix": "payloads/fake_factors/sm/2023",
    "2023postBPix": "payloads/fake_factors/sm/2023",
    "2024": "payloads/fake_factors/sm/2024",
    "2025": "payloads/fake_factors/sm/2025",
    "2026": "payloads/fake_factors/sm/2025",  # to update later on
}
PAYLOADS = {
    "et": _RUN3_PAYLOADS,
    "mt": {"2018": "payloads/fake_factors/sm/2018/with_embedding", **_RUN3_PAYLOADS},
    "tt": _RUN3_PAYLOADS,
}

# directory of the classic corrections that stay with the ONNX models (FF_corrections_<scope>.json.gz only)
ML_PAYLOADS = {"mt": {"2018": "payloads/fake_factors_ml/classic_corrections/2018/with_embedding"}}

# ONNX models: scope -> era -> hadronic tau leg -> models, the terms and uncertainties are found by the directories of the models
# (<term>, <process>_DR_SR_correction and fractions, with the variations <directory>_<uncertainty>Up/Down), a term without one stays classic
# model: path with the directory {name} and {kind} (ff or nn_output); processes: order of the outputs of the fractions model
ML = {
    "mt": {
        "2018": {
            2: {
                "model": "payloads/fake_factors_ml/models/{name}/2018/onnx_model/{kind}/model.onnx",
                "processes": ["QCD", "Wjets", "ttbar"],
            }
        }
    }
}


def build_config(
    era: str,
    sample: str,
    scopes: List[str],
    shifts: List[str],
    available_sample_types: List[str],
    available_eras: List[str],
    available_scopes: List[str],
    quantities_map: Union[str, None] = None,
    *,
    analysis: str,
    nanoaod_version: Union[str, None] = None,
) -> FriendTreeConfiguration:
    configuration = FriendTreeConfiguration(
        era,
        sample,
        scopes,
        shifts,
        available_sample_types,
        available_eras,
        available_scopes,
        quantities_map,
    )

    for scope in scopes:
        ml = ML.get(scope, {}).get(era) if USE_ML else None
        payload = (ML_PAYLOADS if ml else PAYLOADS)[scope][era]
        # samples of another NanoAOD version (e.g. the v14 skims) use <payload>_<version> once it exists
        if nanoaod_version and os.path.exists(os.path.join(os.path.dirname(__file__), f"{payload}_{nanoaod_version}")):
            payload = f"{payload}_{nanoaod_version}"
        ff.add_fake_factors(
            configuration, scope, analysis, era, payload, LEGS[scope],
            NON_CLOSURE, "Tight" if era in RUN2_ERAS else "Medium", ml, SPLIT_INFO,
        )

    configuration.optimize()
    configuration.validate()
    configuration.report()
    return configuration.expanded_configuration()
