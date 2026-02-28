"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide6
from PySide6.QtWidgets import *
from PySide6.QtCore import Signal
from . import *
from typing import Any

class FlipbookManager:
    """
    Object for Flipbook manager
    """
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def createClip(self,filepath) -> Clip:
        """
        self.createClip(filepath) -> creates and return a flipbook clip for the defined filepath.

        @return: hiero.core.Clip
        """
        ...
    def createEffectItem(self,effectType, timelineIn, timelineOut) -> EffectTrackItem:
        """
        self.createEffectItem(effectType, timelineIn, timelineOut) -> creates and return a flipbook Soft Effect with defiend effectType,
        covering the specified timeline in and out range.

        @return: hiero.core.EffectTrackItem
        """
        ...
    def createSequence(self,framerate, outputformat) -> Iterable:
        """
        self.createSequence(framerate, outputformat) -> creates and returns a flipbook sequence with the defined framerate and ouput formar.

        @return: hiero.core.Sequence
        """
        ...
    def setWorkingSpace(self,workingSpace) -> None:
        """
        self.setWorkingSpace(workingSpace) -> sets the colorspace to use as the working space.

        @return: None
        """
        ...
    def updateOCIOConfig(self,ocioConfigPath) -> None:
        """
        self.updateOCIOConfig(ocioConfigPath) -> updates the flipbook OCIO setting with the defined ocio config filename.

        @return: None
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
