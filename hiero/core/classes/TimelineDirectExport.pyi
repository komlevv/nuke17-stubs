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

class TimelineDirectExport:
    """
    Provides an interface for exporting a sequence through Quick Export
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
    def exportSequence(self, sequence:Iterable, dstFileName:str, settings:dict) -> Any:
        """
        self.exportSequence(sequence, dstFileName, settings) -> exports a sequence into a mov output file based on the settings passed.

        @param sequence: hiero.core.Sequence object to be exported
        @param dstFileName: path of the output mov file to be created
        @param settings: dictionary containing the settings for the export
        """
        ...
    def __copy__(self,*args: Any, **kwargs: Any) -> Any:
        """

        """
        ...
