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

class FrameRangePanel(PythonPanel):
    """
    class that creates a Python panel for editing frame ranges
    """
    def __init__(self, initalStart, initialEnd) -> Any:
        """
        Constructor that takes 2 arguments for the initial start and end frame numbers
        """
        ...
    def showDialog(self) -> Any:
        """
        show panel dialog, returns if accept was pressed
        """
        ...
    accept: Any = None
    add: Any = None
    addCallback: Any = None
    addKnob: Any = None
    addToPane: Any = None
    cancel: Any = None
    close: Any = None
    create: Any = None
    destroy: Any = None
    finishModalDialog: Any = None
    height: Any = None
    hide: Any = None
    isEnabled: Any = None
    isValid: Any = None
    knobChanged: Any = None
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
