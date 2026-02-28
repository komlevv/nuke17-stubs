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

class ViewerCaptureDialog(FlipbookDialog):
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
    def __init__(self, dialogState, groupContext, node) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def knobChanged(self, knob) -> Any:
        """

        """
        ...
    def _getIntermediateFileType(self) -> Any:
        """

        """
        ...
    def captureViewer(self) -> Any:
        """
        Return an instance of a CaptureViewer class, which when executed captures the viewer.
    
        """
        ...
    ShowWarning: Any = None
    accept: Any = None
    add: Any = None
    addCallback: Any = None
    addKnob: Any = None
    addToPane: Any = None
    backgroundRenderAvailable: Any = None
    cancel: Any = None
    close: Any = None
    create: Any = None
    deprecatedWarningShown: Any = None
    destroy: Any = None
    extractContainerNodes: Any = None
    finishModalDialog: Any = None
    flipbookKnobs: Any = None
    frameserverRenderAvailable: Any = None
    getNodeSelection: Any = None
    height: Any = None
    hide: Any = None
    isBackgrounded: Any = None
    isEnabled: Any = None
    isFrameserverEnabled: Any = None
    isTimelineWrite: Any = None
    isValid: Any = None
    knobChangedCallback: Any = None
    knobs: Any = None
    ok: Any = None
    readKnobs: Any = None
    reject: Any = None
    removeCallback: Any = None
    removeKnob: Any = None
    renderContainsContainers: Any = None
    renderToFrameServer: Any = None
    run: Any = None
    saveFileToRender: Any = None
    setEnabled: Any = None
    setMaximumSize: Any = None
    setMinimumSize: Any = None
    setTooltip: Any = None
    setVisible: Any = None
    shouldShowBGRender: Any = None
    show: Any = None
    showModal: Any = None
    showModalDialog: Any = None
    tooltip: Any = None
    width: Any = None
    writeKnobs: Any = None
