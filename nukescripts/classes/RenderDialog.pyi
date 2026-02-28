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

class RenderDialog(ExecuteDialog):
    """
    Dialog
    """
    deprecatedWarningShown = False
    shouldShowBGRender = False
    ShowWarning = True
    def _titleString(self) -> Any:
        """

        """
        ...
    def _idString(self) -> Any:
        """

        """
        ...
    def __init__(self, dialogState, groupContext, nodeSelection=[], exceptOnError=True, allowFrameServer=True) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def _addPreKnobs(self) -> Any:
        """
        Add knobs that must appear before the render knobs.
        """
        ...
    def _showDeprecatedWarningMessage(self) -> Any:
        """

        """
        ...
    def _addTrailingKnobs(self) -> Any:
        """
        Add knobs that must appear at the very end.
        """
        ...
    def _getBackgroundLimits(self) -> Any:
        """

        """
        ...
    def knobChanged(self, knob) -> Any:
        """

        """
        ...
    def isBackgrounded(self) -> Any:
        """
        Return whether the background rendering option is enabled.
        """
        ...
    def isFrameserverEnabled(self) -> Any:
        """
        Return whether the frame server option is enabled.
        """
        ...
    def backgroundRenderAvailable(self) -> Any:
        """
        Return whether background rendering should be allowed for this render
        """
        ...
    def frameserverRenderAvailable(self) -> Any:
        """

        """
        ...
    def extractContainerNodes(self, nodeSelection) -> Any:
        """

        """
        ...
    def isTimelineWrite(self) -> Any:
        """

        """
        ...
    def saveFileToRender(self, prefix, forceSaveNew) -> Any:
        """

        """
        ...
    def getNodeSelection(self) -> Any:
        """

        """
        ...
    def renderContainsContainers(self) -> Any:
        """

        """
        ...
    def renderToFrameServer(self, frame_ranges, views) -> Any:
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
