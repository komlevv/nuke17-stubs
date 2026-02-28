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

class GeoSelectionItem(pybind11_object):
    """

    """
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def getPath(self: _nuke.GeoSelectionItem) -> Any:
        """
        getPath(self: _nuke.GeoSelectionItem) -> object
        """
        ...
    def getObject(self: _nuke.GeoSelectionItem) -> Any:
        """
        getObject(self: _nuke.GeoSelectionItem) -> bool
        """
        ...
    def getVertices(self: _nuke.GeoSelectionItem) -> Any:
        """
        getVertices(self: _nuke.GeoSelectionItem) -> List[float]
        """
        ...
    def getVertexWeights(self: _nuke.GeoSelectionItem) -> Any:
        """
        getVertexWeights(self: _nuke.GeoSelectionItem) -> List[float]
        """
        ...
    def getFaces(self: _nuke.GeoSelectionItem) -> Any:
        """
        getFaces(self: _nuke.GeoSelectionItem) -> List[float]
        """
        ...
    def getFaceWeights(self: _nuke.GeoSelectionItem) -> Any:
        """
        getFaceWeights(self: _nuke.GeoSelectionItem) -> List[float]
        """
        ...
    def getWorldPoints(self: _nuke.GeoSelectionItem, arg0: object, time: float = nan) -> Any:
        """
        getWorldPoints(self: _nuke.GeoSelectionItem, arg0: object, time: float = nan) -> List[nukemath.Vector3]
        """
        ...
    def getWorldNormals(self: _nuke.GeoSelectionItem, arg0: object, time: float = nan) -> Any:
        """
        getWorldNormals(self: _nuke.GeoSelectionItem, arg0: object, time: float = nan) -> List[nukemath.Vector3]
        """
        ...
