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

class FlipbookDialog(RenderDialog):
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
    def __init__(self, dialogState, groupContext, node, takeNodeSettings) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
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
    def fixedAudioFlipbookDialogPostKnobs(self) -> Any:
        """

        """
        ...
    def flipbookKnobs(self) -> Any:
        """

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
    def _selectedFlipbook(self) -> Any:
        """

        """
        ...
    def _lutFromViewer(self, viewerName='') -> Any:
        """

        """
        ...
    def _isViewerSettingKnob(self, knob) -> Any:
        """

        """
        ...
    def _setKnobAndStore(self, knob, val) -> Any:
        """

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
    def _getIntermediatePath(self) -> Any:
        """
        Get the path for the temporary files. May be filled in using printf syntax.
        """
        ...
    def _requireIntermediateNodeNew(self, nodeToTest) -> Any:
        """

        """
        ...
    def _getBurninWriteColorspace(self) -> Any:
        """
        Helper function to get the appropriate colorspace to set on the Write node when burning the
        viewer color transform into the render.
        """
        ...
    def _createIntermediateNode(self) -> Any:
        """
        Create a write node to render out the current node so that output may be used for flipbooking.
        """
        ...
    def _getLUT(self) -> Any:
        """

        """
        ...
    def _getAudio(self) -> Any:
        """

        """
        ...
    def _getOptions(self, nodeToFlipbook) -> Any:
        """

        """
        ...
    def run(self) -> Any:
        """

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
