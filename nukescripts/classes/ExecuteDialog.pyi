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

class ExecuteDialog(PythonPanel):
    """
    Dialog
    """
    def _titleString(self) -> Any:
        """

        """
        ...
    def _idString(self) -> Any:
        """

        """
        ...
    def _addLeadingKnobs(self) -> Any:
        """
        Add knobs that must appear first.
        """
        ...
    def _addPreKnobs(self) -> Any:
        """
        Add knobs that must appear before the render knobs.
        """
        ...
    def _addPostKnobs(self) -> Any:
        """
        Add knobs that must appear after the render knobs.
        """
        ...
    def _addTrailingKnobs(self) -> Any:
        """
        Add knobs that must appear at the very end.
        """
        ...
    def _getDefaultViews(self) -> Any:
        """

        """
        ...
    def _addViewKnob(self) -> Any:
        """
        Add knobs for view selection.
        """
        ...
    def addKnob(self, knob) -> Any:
        """
        Add the knob and make sure it cannot be animated.
        """
        ...
    def __init__(self, dialogState, groupContext, nodeSelection=[], exceptOnError=True) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def _addKnobs(self) -> Any:
        """

        """
        ...
    def knobChanged(self, knob) -> Any:
        """

        """
        ...
    def _setFrameRangeFromSource(self, source) -> Any:
        """

        """
        ...
    def _frameRangeFromViewer(self, viewer, frameRange) -> Any:
        """
        Set the framerange knob to have the framerange from the given viewer.
        """
        ...
    def _selectedViews(self) -> Any:
        """

        """
        ...
    def addToPane(self) -> Any:
        """

        """
        ...
    def run(self) -> Any:
        """

        """
        ...
    accept: Any = None
    add: Any = None
    addCallback: Any = None
    cancel: Any = None
    close: Any = None
    create: Any = None
    destroy: Any = None
    finishModalDialog: Any = None
    height: Any = None
    hide: Any = None
    isEnabled: Any = None
    isValid: Any = None
    knobChangedCallback: Any = None
    knobs: Any = None
    ok: Any = None
    readKnobs: Any = None
    reject: Any = None
    removeCallback: Any = None
    removeKnob: Any = None
    setEnabled: Any = None
    setMaximumSize: Any = None
    setMinimumSize: Any = None
    setTooltip: Any = None
    setVisible: Any = None
    show: Any = None
    showModal: Any = None
    showModalDialog: Any = None
    tooltip: Any = None
    width: Any = None
    writeKnobs: Any = None
