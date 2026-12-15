"""nn_config with the STXS stage-1.2 models (one class per training class of TAUER common/training_stxs_classes.yaml)"""
import functools

from code_generation.friend_trees import FriendTreeConfiguration  # noqa: F401, generate.py picks friend configs by this class

from . import nn_config as base


@functools.wraps(base.build_config)  # generate.py reads its signature
def build_config(*args, **kwargs):
    base.MODEL_DIR = "payloads/DNN_stage1p2"
    return base.build_config(*args, **kwargs)
