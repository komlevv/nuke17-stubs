"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class GeoSelection(pybind11_object):
    """

    """
    def __init__(self: _nuke.GeoSelection) -> Any:
        """
        __init__(self: _nuke.GeoSelection) -> None
        """
        ...
    def __getitem__(self: _nuke.GeoSelection, arg0: str) -> Any:
        """
        __getitem__(self: _nuke.GeoSelection, arg0: str) -> Foundry::Python::GeoSelectionItem
        """
        ...
    def __len__(self: _nuke.GeoSelection) -> Any:
        """
        __len__(self: _nuke.GeoSelection) -> int
        """
        ...
    def __iter__(self: _nuke.GeoSelection) -> Any:
        """
        __iter__(self: _nuke.GeoSelection) -> Iterator
        """
        ...
    def selectObject(self: _nuke.GeoSelection, arg0: str) -> Any:
        """
        selectObject(self: _nuke.GeoSelection, arg0: str) -> None
        """
        ...
    def selectVertices(self: _nuke.GeoSelection, primPath: str, vertices: List[float], vertexWeights: List[float] = []) -> Any:
        """
        selectVertices(self: _nuke.GeoSelection, primPath: str, vertices: List[float], vertexWeights: List[float] = []) -> None

        Select vertices, also sets vertex weights if given
        """
        ...
    def selectFaces(self: _nuke.GeoSelection, primPath: str, faces: List[float], faceWeights: List[float] = []) -> Any:
        """
        selectFaces(self: _nuke.GeoSelection, primPath: str, faces: List[float], faceWeights: List[float] = []) -> None

        Select faces, also sets face weights if given
        """
        ...
