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

class PythonPanel(Dialog):
    """
    Dialog
    """
    def __init__(self, title='', id='', scrollable=True) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def addCallback(self) -> Any:
        """

        """
        ...
    def removeCallback(self) -> Any:
        """

        """
        ...
    def addKnob(self, knob) -> Any:
        """

        """
        ...
    def removeKnob(self, knob) -> Any:
        """

        """
        ...
    def knobs(self) -> Any:
        """

        """
        ...
    def writeKnobs(self, flags) -> Any:
        """

        """
        ...
    def readKnobs(self, s) -> Any:
        """

        """
        ...
    def knobChangedCallback(self, knob) -> Any:
        """

        """
        ...
    def knobChanged(self, knob) -> Any:
        """

        """
        ...
    def finishModalDialog(self, result) -> Any:
        """

        """
        ...
    def ok(self) -> Any:
        """

        """
        ...
    def cancel(self) -> Any:
        """

        """
        ...
    def create(self) -> Any:
        """

        """
        ...
    def show(self) -> Any:
        """
        Show the widget.
        """
        ...
    def hide(self) -> Any:
        """
        Hide the widget.
        """
        ...
    def showModalDialog(self, defaultKnobText='') -> Any:
        """

        """
        ...
    def _makeOkCancelButton(self) -> Any:
        """

        """
        ...
    def showModal(self, defaultKnobText='') -> Any:
        """
        Show the dialog as modal, and wait for it to be dismissed.
        """
        ...
    def addToPane(self, pane=None) -> Any:
        """

        """
        ...
    def accept(self) -> Any:
        """

        """
        ...
    def reject(self) -> Any:
        """

        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables
        """
        ...
    add: Any = None
    close: Any = None
    destroy: Any = None
    height: Any = None
    isEnabled: Any = None
    isValid: Any = None
    setEnabled: Any = None
    setMaximumSize: Any = None
    setMinimumSize: Any = None
    setTooltip: Any = None
    setVisible: Any = None
    tooltip: Any = None
    width: Any = None
