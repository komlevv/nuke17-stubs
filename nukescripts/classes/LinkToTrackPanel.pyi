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

class LinkToTrackPanel(PythonPanel):
    """
    This panel offers the user a selection of Tracker nodes in the project and
    returns an expression referencing either the Tracker's 'translate' knob or
    computing the average value of the selected track points on the node.
    """
    def __init__(self, groupContext) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def _updateEverything(self) -> Any:
        """

        """
        ...
    def _updateLinkableKnobInfo(self) -> Any:
        """

        """
        ...
    def _updatePointsEnabled(self) -> Any:
        """
        Enable the track point bools when linking to position; disable otherwise.
        """
        ...
    def _updateExpression(self) -> Any:
        """
        Update the expression to reflect the current settings.
        """
        ...
    def knobChanged(self, knob) -> Any:
        """

        """
        ...
    def addToPane(self) -> Any:
        """

        """
        ...
    accept: Any = None
    add: Any = None
    addCallback: Any = None
    addKnob: Any = None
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
