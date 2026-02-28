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

class NukeProfiler(object):
    """

    """
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def setPathToFile(self, filename) -> Any:
        """

        """
        ...
    def indentString(self) -> Any:
        """

        """
        ...
    def OpenTag(self, tagName, optionsDict={}, closeTag=False) -> Any:
        """

        """
        ...
    def CloseTag(self, tagName) -> Any:
        """

        """
        ...
    def WriteDictInner(self, dictToWrite) -> Any:
        """

        """
        ...
    def NodeProfile(self, nukeNode, maxEngineVal) -> Any:
        """

        """
        ...
    def initProfileDesc(self) -> Any:
        """

        """
        ...
    def writeXMLInfo(self) -> Any:
        """

        """
        ...
    def resetTimersAndStartProfile(self) -> Any:
        """

        """
        ...
    def writeProfileDesc(self) -> Any:
        """

        """
        ...
    def addFrameProfileAndResetTimers(self) -> Any:
        """

        """
        ...
    def endProfile(self) -> Any:
        """

        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
